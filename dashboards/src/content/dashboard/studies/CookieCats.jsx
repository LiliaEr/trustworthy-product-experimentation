import React, { useState } from 'react';
import { DataComponent, DataTable, Dropdown, EvidenceChart, MetricCard, Section, SectionHeader, SortableRegion, SortableItem, useDataApp } from '../../../data-app-public.jsx';
import { groupNames, metricNames, scenarioNames, number, percent, signed } from '../../shared/format.js';
import { IntervalPlot } from '../../shared/IntervalPlot.jsx';

export function CookieCats() {
  const {reviewedRows} = useDataApp();
  const [metric, setMetric] = useState('retention_7');
  const [range, setRange] = useState('100');
  const effects = reviewedRows('cc_effects');
  const groups = reviewedRows('cc_groups');
  const sensitivity = reviewedRows('cc_sensitivity');
  const metaRows = reviewedRows('cc_audit_meta');
  const meta = metaRows[0];
  const d7 = effects.find(row => row.metric === 'retention_7');
  const selected = effects.find(row => row.metric === metric);
  if (!meta || !d7 || !selected || groups.length !== 2) return <p role="alert">Не хватает результатов Cookie Cats. Выполните ноутбук и обновите данные витрины.</p>;
  const comparison = groups.map(row => ({group: groupNames[row.version], 'Удержание (%)': row[metric === 'retention_7' ? 'retention_d7' : 'retention_d1'] * 100}));
  const allocation = groups.map(row => ({group: groupNames[row.version], players: row.players, share: percent(row.players/meta.n)}));
  const intervals = effects.filter(row => row.metric !== 'sum_gamerounds').map(row => ({label: metricNames[row.metric], effect:row.difference*100, low:row.ci_low*100, high:row.ci_high*100}));
  const roundIntervals = sensitivity.map(row => ({label:scenarioNames[row.scenario] + (row.scenario === 'pooled_p99_winsorization' ? ` = ${meta.pooled_p99_cap}` : ''), effect:row.difference, low:row.ci_low, high:row.ci_high}));
  const distribution = reviewedRows('cc_distribution').filter(row => row.rounds <= Number(range));
  const cdf = distribution.map(row => ({...row, group:groupNames[row.version], cumulativeRate:row.cdf}));
  const binSource = reviewedRows('cc_round_bins');
  const binRows = binSource.map(row => ({...row, group:groupNames[row.version], 'Доля игроков (%)':row.share_pct}));
  const columns = [
    {field:'label',label:'Метрика'}, {field:'controlText',label:'Барьер 30'}, {field:'treatmentText',label:'Барьер 40'},
    {field:'effectText',label:'Разность / 95% ДИ'}, {field:'p',label:'p перестановок'}, {field:'q',label:'BH q'},
  ];
  const resultRows = effects.map(row => {
    const scale = row.metric === 'sum_gamerounds' ? 1 : 100;
    const unit = scale === 100 ? 'п.п.' : 'раунда';
    return {label:metricNames[row.metric], controlText:scale===100?percent(row.control):number(row.control,2), treatmentText:scale===100?percent(row.treatment):number(row.treatment,2), effectText:`${signed(row.difference*scale)} ${unit} [${number(row.ci_low*scale,2)}; ${number(row.ci_high*scale,2)}]`, p:number(row.permutation_p,5), q:number(row.fdr_q,5)};
  });
  return <article className="study-page">
    <DataComponent id="cc-decision" queryId="cc_effects" queryIds={['cc_effects','cc_audit_meta']} kind="custom" variant="plain" title="Cookie Cats: сохранить барьер на уровне 30" displayRows={resultRows} sourceRowsByQuery={{cc_effects:effects, cc_audit_meta:metaRows}}>
      <p className="decision-summary" data-editable-id="cc-decision-text" data-editable-narrative>По доступной выгрузке перенос барьера на 40 не поддерживается. Сохраняем барьер 30, пока проверяются назначение и полные окна D7; причинная интерпретация отрицательной оценки D7 остаётся условной.</p>
      <div className="scope-line"><span>Игрок — единица анализа</span><span>Срез по всей выгрузке</span><span>Даты наблюдения неизвестны</span></div>
    </DataComponent>
    <SortableRegion id="cc-metrics" variant="canvas" columns={12} spacing="standard" rows={[{id:'cc-topline',kind:'metrics',items:['cc-players','cc-d7','cc-srm']}]} label="Основные показатели">
      <SortableItem id="cc-players" kind="metric" span={4}><MetricCard id="cc-players" queryId="cc_groups" title="Игроков в эксперименте" value={number(meta.n)} displayRows={groups} sourceRows={groups} periodLabel={`${number(groups[0].players)} в контроле · ${number(groups[1].players)} в эксперименте`}/></SortableItem>
      <SortableItem id="cc-d7" kind="metric" span={4}><MetricCard id="cc-d7" queryId="cc_effects" title="Разность удержания D7" value={`${signed(d7.difference*100)} п.п.`} displayRows={[d7]} sourceRows={[d7]} periodLabel={`95% ДИ [${number(d7.ci_low*100,2)}; ${number(d7.ci_high*100,2)}] п.п.`}/></SortableItem>
      <SortableItem id="cc-srm" kind="metric" span={4}><MetricCard id="cc-srm" queryId="cc_audit_meta" title="SRM при ожидаемом сплите 50/50" value={`p = ${number(meta.srm_p,4)}`} displayRows={metaRows} sourceRows={metaRows} periodLabel="Ниже диагностического порога 0,01"/></SortableItem>
    </SortableRegion>
    <div className="study-warning">Сплит 50/50 — предположение. Интервалы показывают выборочную неопределённость при корректном назначении; неизвестное смещение из-за состава выгрузки в них не входит.</div>
    <Section id="cc-retention-heading" title="Удержание" columns={2} spacing="after-metrics">
      <EvidenceChart id="cc-retention-levels" queryId="cc_groups" title="Уровни удержания" rows={comparison} sourceRows={groups} height={260}
        headerControls={<Dropdown label="Метрика" showLabel value={metric} onChange={setMetric} choices={['retention_7','retention_1']} choiceLabels={metricNames}/>}
        spec={{type:'bar',x:'group',y:'Удержание (%)',valueDecimals:2,showXAxisLabel:false,showLegend:false,stackable:false}}>
        <p className="chart-caption">{metricNames[metric]}: {percent(selected.control)} и {percent(selected.treatment)}; разность {signed(selected.difference*100)} п.п.</p>
      </EvidenceChart>
      <DataComponent id="cc-retention-ci" queryId="cc_effects" kind="custom" variant="card" title="Разности и 95%-е интервалы" displayRows={intervals} sourceRows={effects.filter(row=>row.metric!=='sum_gamerounds')}>
        <IntervalPlot rows={intervals} unit="п.п."/>
        <p className="chart-caption">Интервал D7 не включает ноль. Для D1 ноль входит в интервал; это не доказывает безопасность изменения.</p>
      </DataComponent>
    </Section>
    <Section id="cc-validity-heading" title="Состав выборки" columns={2}>
      <EvidenceChart id="cc-allocation" queryId="cc_groups" title="Назначение по группам" rows={allocation} sourceRows={groups} height={210} spec={{type:'horizontalBar',x:'group',y:'players',showXAxisLabel:false,showLegend:false,valueDecimals:0}}/>
      <DataComponent id="cc-checks" queryId="cc_quality" queryIds={['cc_quality','cc_audit_meta']} kind="custom" variant="card" title="Что удалось проверить" displayRows={reviewedRows('cc_quality')} sourceRowsByQuery={{cc_quality:reviewedRows('cc_quality'),cc_audit_meta:metaRows}}>
        <ul className="check-list"><li>Уникальных игроков: <strong>{number(reviewedRows('cc_quality')[0]?.unique_users)}</strong></li><li>Строк с пропусками: <strong>{number(reviewedRows('cc_quality')[0]?.rows_with_nulls)}</strong></li><li>Повторов / пустых ID: <strong>{number(reviewedRows('cc_quality')[0]?.duplicate_or_null_user_rows)}</strong></li></ul>
        <p className="chart-caption">Внутренние проверки файла пройдены. План распределения, полноту выгрузки и зрелость D7 без исходных логов проверить нельзя.</p>
      </DataComponent>
    </Section>
    <Section id="cc-rounds-heading" title="Насколько устойчив результат по раундам?" columns={2}>
      <DataComponent id="cc-round-sensitivity" queryId="cc_sensitivity" kind="custom" variant="card" title="Три сценария обработки хвоста" displayRows={roundIntervals} sourceRows={sensitivity}>
        <IntervalPlot rows={roundIntervals} unit="раунды/игрок"/>
        <p className="chart-caption">Максимум контроля — {number(meta.max_rounds)} раунда. Без этого наблюдения разность почти исчезает. Природа записи не установлена: без сырых событий нельзя исключить бота или ошибку логирования. Основной анализ сохраняет всех игроков; связь с SRM не доказана.</p>
      </DataComponent>
      <DataComponent id="cc-round-method" queryId="cc_audit_meta" queryIds={['cc_audit_meta','cc_sensitivity']} kind="custom" variant="card" title="Как читать чувствительность" displayRows={metaRows} sourceRowsByQuery={{cc_audit_meta:metaRows,cc_sensitivity:sensitivity}}>
        <p className="method-number">{number(meta.bca_low,2)} … {number(meta.bca_high,2)}</p><p className="chart-caption">Дополнительный BCa-интервал исходной разности, раунды на игрока.</p>
        <p>Ограничение по общему p99 меняет оцениваемую величину. Исключение максимума — диагностика после просмотра данных. Эти сценарии не заменяют исходную оценку.</p>
      </DataComponent>
    </Section>
    <Section id="cc-distribution-heading" title="Распределение раундов" columns={2}>
      <EvidenceChart id="cc-ecdf" queryId="cc_distribution" title="Накопленная доля игроков" rows={cdf} sourceRows={distribution} height={270}
        headerControls={<Dropdown label="Диапазон раундов" showLabel value={range} onChange={setRange} choices={['100','1000','50000']} choiceLabels={{100:'0–100',1000:'0–1 000',50000:'Весь диапазон'}}/>}
        spec={{type:'line',x:'rounds',y:'cumulativeRate',series:'group',stackable:false,valueDecimals:2,xLabel:'Суммарные раунды',legend:{labels:{'Барьер 30':'Барьер 30','Барьер 40':'Барьер 40'}}}}>
        <p className="chart-caption">Диапазон меняет только масштаб просмотра. Накопленные доли рассчитаны по всем игрокам каждой группы.</p>
      </EvidenceChart>
      <EvidenceChart id="cc-round-bins" queryId="cc_round_bins" title="Область 15–59 раундов" rows={binRows} sourceRows={binSource} height={270}
        spec={{type:'bar',x:'bin',y:'Доля игроков (%)',series:'group',stackable:false,valueDecimals:2,showXAxisLabel:false}}>
        <p className="chart-caption">Интервалы по пять раундов, знаменатель — все игроки группы. Раунды не равны достигнутому уровню.</p>
      </EvidenceChart>
    </Section>
    <Section id="cc-inference-heading" title="Точные оценки">
      <DataComponent id="cc-results" queryId="cc_effects" kind="table" title="Эффекты по трём метрикам" displayRows={resultRows} sourceRows={effects}>
        <DataTable rows={resultRows} columns={columns} searchable={false} label="Оценки эффектов Cookie Cats"/>
        <p className="chart-caption">Для бинарного удержания среднее равно доле. Бутстрэп и перестановки применены ко всем трём метрикам. D7 — ретроспективно выбранная основная метрика. BH по трём перестановочным p — отдельное исследовательское сравнение; поправка не устраняет выбор гипотез после просмотра данных. Интервалы маргинальные.</p>
      </DataComponent>
    </Section>
    <Section id="cc-methods-heading" title="Параметры и следующий шаг" columns={2}>
      <DataComponent id="cc-design" queryId="cc_audit_meta" kind="custom" variant="card" title="Пример планирования повторного теста" displayRows={metaRows} sourceRows={metaRows}>
        <dl className="design-list"><dt>Исходное D7 / абсолютный MDE</dt><dd>{percent(meta.baseline_d7)} / {number(meta.absolute_mde*100)} п.п.</dd><dt>Мощность / двусторонний α</dt><dd>{number(meta.power*100)}% / {number(meta.alpha,2)}</dd><dt>Игроков на группу</dt><dd>{number(meta.per_arm_n)}</dd></dl>
        <p className="chart-caption">При MDE 1 п.п. планируется 1 000 дополнительных D7-возвратов на 100 000 игроков. Это допущение, требующее продуктового обоснования. Размер относится только к основной проверке против нуля, без мощности защитных метрик.</p>
      </DataComponent>
      <DataComponent id="cc-next-step" queryId="cc_audit_meta" kind="custom" variant="card" title="Что нужно для решения" displayRows={metaRows} sourceRows={metaRows}>
        <ol className="next-list"><li>Подтвердить плановый сплит и сверить назначение с выгрузкой.</li><li>Проверить окна D7 и происхождение экстремального числа раундов.</li><li>При необъяснённом дисбалансе повторить эксперимент с фиксированным планом.</li></ol>
        <p>Предлагаемые защитные пороги: D1 −0,5 п.п.; средние раунды −5%. Это допущения для будущего теста; безопасность текущими проверками не установлена.</p>
        <p className="chart-caption">Бутстрэп: {number(meta.bootstrap_resamples)} выборок; перестановки: {number(meta.permutation_resamples)}; seed {meta.seed}.</p>
      </DataComponent>
    </Section>
  </article>;
}
