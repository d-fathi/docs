PyAMS
=====

**Python for Analog and Mixed Signals**

Draw a circuit, simulate it and look at the waveforms, or write it in Python.
DC, transient and AC analyses with custom models.

* **PyAMS software:** schematic capture, symbol design and waveform viewer
* **Custom models** written as plain Python classes
* **130+ ready-made models,** from resistors to MOSFETs, op-amps, logic gates and control blocks
* **Free and open source,** distributed under the MIT license

.. image:: https://img.shields.io/pypi/v/pyams-lib.svg
    :target: https://pypi.org/project/pyams-lib/
    :alt: PyPI version

.. image:: https://img.shields.io/github/license/d-fathi/PyAMS.svg
    :target: https://github.com/d-fathi/PyAMS/blob/main/LICENSE
    :alt: License

PyAMS software
--------------

The **PyAMS software** is a desktop application for Windows and Linux. It gathers everything needed to design and
simulate a circuit in one window, with one tab per file. Download it from https://pyams.sf.net and follow
:doc:`software/getting_started`.

* **Schematic editor:** place symbols from the library, draw wires and buses, add probes, notes and analysis
  blocks. See :doc:`software/schematic`.
* **Symbol editor:** draw your own symbols and link them to a Python model. See :doc:`software/symbols`.
* **Simulation:** DC operating point, DC sweep, transient (time domain) and AC analyses, run by the ``pyams``
  library. See :doc:`software/analysis`.
* **Waveform viewer:** interactive Plotly plots with zoom and PNG export, and a logic viewer for digital signals
  and buses. See :doc:`software/analysis`.
* **Live simulation:** operate switches, sliders and knobs while the circuit runs, and watch LEDs, gauges,
  7-segment displays and scopes react. See :doc:`software/live`.
* **Python models:** open the Python model of a symbol, or create a new one, in the built-in editor.
  See :doc:`software/models`.
* **Python Manager:** install a private Python and its packages from inside the application.
  See :doc:`software/python_manager`.
* **Ready-to-run demos:** 41 circuits, from a resistor divider to a chaotic Chua oscillator.
  See :doc:`software/demos`.

Other ways to use PyAMS
-----------------------

The software covers most needs. These two options are for people who prefer to work in VS Code or in their own
Python scripts.

**VS Code extension.** The same CAD editor, inside Visual Studio Code, next to your Python files. In VS Code open
*Extensions*, search for "PyAMS" and install it, or use the `Marketplace page <https://marketplace.visualstudio.com/items?itemName=PyAMS.PyAMS>`_.

**Python library.** ``pyams-lib`` is the simulation engine of the software, and it can be used alone from any Python
script (Python 3 and PyPy; Linux, Windows and macOS):

.. code-block:: sh

    pip install pyams-lib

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

See :doc:`simulation` and :doc:`modeling`, and :doc:`installation` to install everything.

Links
-----

* Website and downloads: https://pyams.sf.net
* Source code: https://github.com/d-fathi/PyAMS
* VS Code extension: https://marketplace.visualstudio.com/items?itemName=PyAMS.PyAMS
* Python package: https://pypi.org/project/pyams-lib/
* Support the project: https://www.patreon.com/PyAMS

.. toctree::
   :maxdepth: 2
   :caption: PyAMS software

   software/index

.. toctree::
   :maxdepth: 2
   :caption: Other ways to use PyAMS

   modeling
   simulation
   options
   models/index
   examples/index
   api

.. toctree::
   :maxdepth: 1
   :caption: About

   overview
   features
   installation
   news
   release_history
