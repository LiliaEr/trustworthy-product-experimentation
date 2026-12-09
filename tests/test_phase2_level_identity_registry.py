"""Regression tests: lossless validation evidence, never BigQuery access."""
import gzip
import json
import math
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from scripts import validate_phase2_level_identity as registry


class RegistryCodecTests(TestCase):
    def roundtrip(self, value):
        encoded = registry.encode_evidence(value)
        wire = json.dumps(encoded, allow_nan=False)
        restored = registry.decode_evidence(json.loads(wire))
        self.assertEqual(registry.encode_evidence(restored), encoded)
        return restored

    def test_tuple_keys_are_entries_not_stringified(self):
        value = {('1', 'A'): 7, ('1', 'B'): 3}
        encoded = registry.encode_evidence(value)
        self.assertEqual(encoded[registry.CODEC_TAG], 'mapping')
        self.assertEqual(len(encoded['entries']), 2)
        self.assertEqual(encoded['entries'][0]['key'][registry.CODEC_TAG], 'tuple')
        self.assertEqual(self.roundtrip(value), value)

    def test_nested_dictionaries_preserve_expected_and_actual(self):
        value = {'checks': [{'expected': {('x', 1): {'nested': {(2, None): [1, (2, 3)]}}},
                              'actual': {('x', 1): {'nested': {(2, None): [1, (2, 3)]}}}}]}
        self.assertEqual(self.roundtrip(value), value)

    def test_composite_components_and_exact_types(self):
        key = ('1', 1, 1.0, True, None, date(2018, 6, 12), ('nested', 2**70))
        restored = self.roundtrip({key: 'evidence'})
        actual = next(iter(restored))
        self.assertEqual(actual, key)
        self.assertEqual([type(v) for v in actual], [type(v) for v in key])
        self.assertIs(type(actual[-1]), tuple)
        self.assertIs(type(actual[-1][1]), int)
        self.assertEqual(actual[-1][1], 2**70)

    def test_separator_like_components_cannot_collide(self):
        value = {('A|B', 'C'): 1, ('A', 'B|C'): 2, ('', None): 3, ('None', ''): 4}
        self.assertEqual(len(self.roundtrip(value)), 4)
        self.assertEqual(self.roundtrip(value), value)

    def test_tuple_and_list_values_do_not_merge(self):
        actual = self.roundtrip({'tuple': (1, 2), 'list': [1, 2]})
        self.assertIs(type(actual['tuple']), tuple)
        self.assertIs(type(actual['list']), list)

    def test_reserved_tag_like_dictionary_is_ordinary_evidence(self):
        value = {registry.CODEC_TAG: 'tuple', 'items': ['original', 1],
                 'nested': {registry.CODEC_TAG: 'unknown', 'entries': []}}
        self.assertEqual(self.roundtrip(value), value)

    def test_float_precision_signed_zero_and_nonfinite_strict_json(self):
        values = [1.0, 0.1, -0.0, math.inf, -math.inf, math.nan]
        actual = self.roundtrip(values)
        self.assertTrue(all(type(v) is float for v in actual))
        self.assertEqual(actual[0].hex(), values[0].hex())
        self.assertEqual(actual[1].hex(), values[1].hex())
        self.assertEqual(math.copysign(1, actual[2]), -1)
        self.assertEqual(actual[3:5], values[3:5])
        self.assertTrue(math.isnan(actual[5]))

    def test_all_statuses_and_duplicate_records_preserved(self):
        records = [{'record_id': i+1, 'expected': {('key', i): i},
                    'actual': {('key', i): i}, 'status': status, 'source': 'fixture'}
                   for i, status in enumerate(['PASS', 'FAIL', 'NOT VERIFIED', 'NOT APPLICABLE'])]
        records.append(dict(records[0]))
        restored = self.roundtrip({'checks': records})
        self.assertEqual(len(restored['checks']), 5)
        self.assertEqual(restored['checks'], records)
        self.assertEqual(restored['checks'][0], restored['checks'][-1])

    def test_plain_and_compressed_registry_roundtrip_all_records(self):
        result = {'checks': [{'expected': {('level', 1): 3}, 'actual': {('level', 1): 3},
                              'status': 'PASS', 'source': 'fixture'}]*17}
        with TemporaryDirectory() as temp:
            for name in ['registry.json', 'registry.json.gz']:
                path = Path(temp)/name
                registry.write_registry(result, path)
                self.assertEqual(registry.read_registry(path), result)
                payload = gzip.decompress(path.read_bytes()) if name.endswith('.gz') else path.read_bytes()
                envelope = json.loads(payload)
                self.assertEqual(envelope['record_count'], 17)
                self.assertEqual(len(envelope['result']['checks']), 17)

    def test_record_count_corruption_is_rejected(self):
        with TemporaryDirectory() as temp:
            path = Path(temp)/'registry.json'
            registry.write_registry({'checks': [{'status': 'PASS'}]}, path)
            envelope = json.loads(path.read_text()); envelope['record_count'] = 0
            path.write_text(json.dumps(envelope))
            with self.assertRaises(ValueError):
                registry.read_registry(path)

    def test_unsupported_value_fails_instead_of_skipping_evidence(self):
        with self.assertRaises(TypeError):
            registry.encode_evidence({'expected': object()})

    def test_failure_retains_all_prior_validation_records(self):
        registry.checks.clear()
        original_write = registry.write_registry
        try:
            with TemporaryDirectory() as temp:
                path = Path(temp)/'failure.json'
                with patch.object(registry, 'write_registry',
                                  side_effect=lambda result, ignored: original_write(result, path)):
                    registry.check('prior', {('x', 1): 1}, {('x', 1): 1}, 'fixture')
                    with self.assertRaises(AssertionError):
                        registry.check('failure', {('x', 2): 1}, {('x', 2): 0}, 'fixture')
                records = registry.read_registry(path)['checks']
                self.assertEqual([r['status'] for r in records], ['PASS', 'FAIL'])
                self.assertEqual(records[0]['expected'], {('x', 1): 1})
                self.assertEqual(records[1]['actual'], {('x', 2): 0})
        finally:
            registry.checks.clear()
