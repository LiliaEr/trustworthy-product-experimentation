"""Выполнить ноутбук в текущем Python-окружении и сохранить результаты."""

import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpecManager
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]


def main():
    path = ROOT / "notebooks/01_cookie_cats_design_and_audit.ipynb"
    with TemporaryDirectory() as temporary_directory:
        kernel = Path(temporary_directory) / "phase1"
        kernel.mkdir()
        specification = {
            "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
            "display_name": "Фаза 1",
            "language": "python",
        }
        (kernel / "kernel.json").write_text(json.dumps(specification), encoding="utf-8")
        manager = KernelManager(
            kernel_name="phase1",
            kernel_spec_manager=KernelSpecManager(kernel_dirs=[temporary_directory]),
        )
        notebook = nbformat.read(path, as_version=4)
        client = NotebookClient(
            notebook,
            km=manager,
            timeout=300,
            resources={"metadata": {"path": str(ROOT)}},
        )
        client.execute()
        nbformat.validate(notebook)
        nbformat.write(notebook, path)
    print(f"Выполнено и сохранено: {path}")


if __name__ == "__main__":
    main()
