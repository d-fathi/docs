# PyAMS documentation

Source of the documentation of **PyAMS** (Python for Analog and Mixed Signals), published at
<https://pyams-lib.readthedocs.io>.

It documents:

* the **PyAMS software** (desktop application): `docs/software/`;
* the **`pyams-lib` Python library**: modeling, simulation, options, the reference of the models and the examples;
* the VS Code extension, which has the same editor as the software.

The software and the extension are developed in <https://github.com/d-fathi/PyAMS>; the library is on
<https://pypi.org/project/pyams-lib/>. Website: <https://pyams.sf.net>.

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
| `docs/software/` | the PyAMS software: window, schematic, symbols, analyses, live simulation, Python Manager, demos |
| `docs/modeling.rst`, `simulation.rst`, `options.rst` | writing models, running analyses, solver options |
| `docs/models/` | one page per model (parameters and equations) |
| `docs/examples/` | complete Python scripts, with their figure in `docs/_static/examples/` |
| `docs/api.rst` | API reference (read from the installed `pyams-lib` by `autodoc`) |
| `.readthedocs.yaml` | Read the Docs build configuration |

File names of the `.rst` pages are in lowercase: Read the Docs runs on Linux, where `News.rst` and `news.rst` are different files.

## License

MIT, see `LICENSE`.
