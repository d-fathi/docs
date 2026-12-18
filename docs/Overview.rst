Overview
========

**PyAMS** (*Python for Analog and Mixed Signals*) is a free and open-source system for designing and simulating
analog and mixed-signal circuits with Python. You can draw a circuit, simulate it and look at the waveforms in the
**PyAMS software**, or write the circuit and its models in Python.

PyAMS software
--------------

The PyAMS software is the main way to use PyAMS. It is a desktop application for Windows and Linux with:

* a **schematic editor** and a **symbol editor**, with a library of 130+ symbols (basic elements, sources,
  semiconductors, analog ICs, digital and mixed-signal blocks, control blocks);
* **DC, transient and AC analyses**, with interactive waveforms and a logic viewer for digital signals and buses;
* a **live simulation** with switches, sliders, LEDs, gauges and scopes;
* a **Python editor** for the models, and a **Python Manager** that installs a private Python;
* 41 ready-to-run demos.

It already contains the ``pyams`` library, so nothing has to be installed with pip. See :doc:`software/index`.

Other ways to use PyAMS
-----------------------

The software covers most needs. These two options are for people who prefer to work in VS Code or in their own
Python scripts.

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * -
     - VS Code extension
     - Python library
   * - **What it is**
     - the CAD editor of the software, inside Visual Studio Code
     - the ``pyams-lib`` package, used from your own Python scripts
   * - **Install**
     - from the VS Code Extensions view (search "PyAMS")
     - ``pip install pyams-lib``
   * - **You work with**
     - schematics, symbols and a waveform viewer, next to your Python files
     - Python code: models, circuit, analysis
   * - **Results**
     - interactive Plotly waveforms
     - NumPy arrays and ``matplotlib`` plots
   * - **The library**
     - already included (only ``numpy`` and ``matplotlib`` are needed)
     - installed by pip

All of them use the same ``pyams`` library and the same models, so a model written for one works in the others.
See :doc:`installation` for the details.

Key features
------------

- **Free and open source**, distributed under the MIT license.
- **Analyses:**

  1. **DC analysis:** steady-state operating point and DC sweeps.
  2. **Transient (time-domain) analysis:** behavior of the circuit over time.
  3. **AC (frequency-domain) analysis:** small-signal frequency response (magnitude and phase).

- **Interactive visualization** of the results with a Plotly-based waveform viewer, or with
  ``matplotlib`` when working directly in Python.
- **Digital and mixed-signal:** gates, flip-flops, counters, ADC and DAC, with bus support and a logic waveform viewer.
- **Behavioral modeling:** write your own elements as Python classes and use them in custom circuit designs.

Links
-----

* Website and downloads: https://pyams.sf.net
* Documentation: https://pyams-lib.readthedocs.io/
* Source code: https://github.com/d-fathi/PyAMS
* Package on PyPI: https://pypi.org/project/pyams-lib/

License
-------

PyAMS is free software distributed under the **MIT** license.
