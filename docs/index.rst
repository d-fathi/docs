PyAMS
=====

**Python for Analog and Mixed Signals**

Draw a circuit, simulate it and look at the waveforms, or write it in Python.
DC, transient and AC analyses with custom models.

* **PyAMS software:** schematic capture, symbol design and waveform viewer
* **Custom models** written as plain Python classes
* **90+ ready-made models,** from resistors to MOSFETs, op-amps and logic gates
* **Free and open source,** distributed under the MIT license

.. image:: https://img.shields.io/pypi/v/pyams-lib.svg
    :target: https://pypi.org/project/pyams-lib/
    :alt: PyPI version

.. image:: https://img.shields.io/pypi/pyversions/pyams-lib.svg
    :target: https://pypi.org/project/pyams-lib/
    :alt: Supported Python versions

.. image:: https://img.shields.io/github/license/d-fathi/pyams.svg
    :target: https://github.com/d-fathi/PyAMS/blob/main/LICENSE
    :alt: License

Get started
-----------

**I want to draw and simulate circuits.** Download the PyAMS software from https://pyams.sf.net, then follow
:doc:`software/getting_started`.

**I want to write circuits and models in Python.** Install the library, then read :doc:`simulation` and :doc:`modeling`:

.. code-block:: sh

    pip install pyams-lib

PyAMS software
--------------

The **PyAMS software** is a desktop application (Windows and Linux) that gathers everything needed to
design and simulate a circuit in one window, with one tab per file:

* **Schematic editor:** place symbols from the library, draw wires and buses, add probes, notes and
  analysis blocks. See :doc:`software/schematic`.
* **Symbol editor:** draw your own symbols and link them to a Python model. See :doc:`software/symbols`.
* **Simulation:** DC operating point, DC sweep, transient (time domain) and AC analyses, run by the
  ``pyams`` library. See :doc:`software/analysis`.
* **Waveform viewer:** interactive Plotly plots with zoom and PNG export, and a logic viewer for digital
  signals and buses. See :doc:`software/analysis`.
* **Live simulation:** operate switches, sliders and knobs while the circuit runs, and watch LEDs, gauges,
  7-segment displays and scopes react. See :doc:`software/live`.
* **Python models:** open the Python model of a symbol, or create a new one, in the built-in editor.
  See :doc:`software/models`.
* **Python Manager:** install a private Python and its packages from inside the application.
  See :doc:`software/python_manager`.
* **Ready-to-run demos:** more than 40 circuits, from a resistor divider to a chaotic Chua oscillator.
  See :doc:`software/demos`.

The same CAD editor is also available as an **extension for Visual Studio Code**, next to your Python files.

PyAMS library
-------------

**PyAMS** (*Python for Analog and Mixed Signals*) is also a Python library, ``pyams-lib``, for modeling and
simulating analog and mixed-signal electronic circuits. The software uses it as its simulation engine, and you
can use it on its own from any Python script:

.. code-block:: python

    from pyams.lib import circuit
    from pyams.models import Resistor, DCVoltage

    V1 = DCVoltage("In", "0");  V1.setParams("Vdc=12V")
    R1 = Resistor("In", "Out"); R1.setParams("R=2kΩ")
    R2 = Resistor("Out", "0");  R2.setParams("R=1kΩ")

    cir = circuit()
    cir.addElements({"V1": V1, "R1": R1, "R2": R2})
    cir.setOutPuts("Out")
    cir.analysis(mode="op")
    print(cir.run())

* It provides **custom models** of electronic components, written as Python classes.
* It simulates circuits in **DC, transient (TR) and AC** modes, with a parametric sweep.
* It plots results with ``matplotlib`` in Python, or with ``Plotly`` in the CAD system.
* It works with **Python 3 and PyPy**, on Linux, Windows and macOS.

See :doc:`overview` to choose between the software and the library, and :doc:`installation` to install them.

Links
-----

* Website and downloads: https://pyams.sf.net
* Source code: https://github.com/d-fathi/PyAMS
* Python package: https://pypi.org/project/pyams-lib/
* Support the project: https://www.patreon.com/PyAMS

.. toctree::
   :maxdepth: 2
   :caption: Contents

   overview
   news
   release_history
   features
   installation
   software/index
   modeling
   simulation
   options
   models/index
   examples/index
   api

Indices
-------

* :ref:`genindex`
* :ref:`search`
