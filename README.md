# PyAMS documentation

**PyAMS** (Python for Analog and Mixed Signals): draw a circuit, simulate it and look at the waveforms, or write it
in Python. This repository holds the source of the documentation, published at <https://pyams-lib.readthedocs.io>.

## What is documented

* **PyAMS software** (the desktop application, the main product): window, schematic editor, symbol editor, analyses,
  live simulation, Python Manager, demos, shortcuts. Pages in `docs/software/`.
* **Other ways to use PyAMS**, for people who prefer VS Code or their own Python scripts: the VS Code extension
  and the `pyams-lib` Python library (modeling, simulation, solver options, the reference of the 130+ models, 40 examples).

## Links

* Website and downloads: <https://pyams.sf.net>
* Source code of the software and the extension: <https://github.com/d-fathi/PyAMS>
* VS Code extension: <https://marketplace.visualstudio.com/items?itemName=PyAMS.PyAMS>
* Python library: <https://pypi.org/project/pyams-lib/>
* Support the project: <https://www.patreon.com/PyAMS>

## Build the documentation locally

```
pip install -r docs/requirements.txt
cd docs
make html            # Windows: make.bat
```

The result is in `docs/_build/html/index.html`.

## Layout

| Folder / file | Content |
| --- | --- |
| `docs/index.rst` | home page |
| `docs/software/` | the PyAMS software |
| `docs/modeling.rst`, `simulation.rst`, `options.rst` | writing models, running analyses, solver options |
| `docs/models/` | one page per model |
| `docs/examples/` | complete Python scripts, with their figure in `docs/_static/examples/` |
| `docs/api.rst` | API reference (read from the installed `pyams-lib` by `autodoc`) |
| `.readthedocs.yaml` | Read the Docs build configuration |

Page file names are lowercase: Read the Docs runs on Linux, where `News.rst` and `news.rst` are different files.

## License

MIT, see `LICENSE`.
