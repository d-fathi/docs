Features
========

PyAMS software
--------------

* **Schematic editor:** symbols library of 130+ elements, wires, buses, probes, HTML notes with formulas, copy and paste.
  See :doc:`software/schematic`.
* **Symbol editor:** draw your own symbols and link them to a Python model. See :doc:`software/symbols`.
* **Analyses from the schematic:** DC sweep, time domain and AC, with a second sweep and solver options.
  See :doc:`software/analysis`.
* **Waveform viewer:** interactive Plotly plots, PNG export, and a logic viewer for digital signals and buses.
* **Live simulation:** switches, buttons, sliders and knobs act on the running circuit; LEDs, 7-segment displays,
  gauges and scopes show the results. See :doc:`software/live`.
* **Python models:** open the model of a symbol, edit it with syntax checking, or create a new one.
  See :doc:`software/models`.
* **Python Manager:** installs a private Python with ``numpy`` and ``matplotlib``. See :doc:`software/python_manager`.
* **41 ready-to-run demos.** See :doc:`software/demos`.
* The same CAD editor is available as an **extension for Visual Studio Code**.

PyAMS library
-------------

The library is the simulation engine of the software, and it can also be used alone from Python.

Modeling
^^^^^^^^

* Write a new element in a few lines: declare signals and parameters, then write the equations in ``analog()``.
* Time derivative ``ddt(x)`` and integral ``idt(x)`` are available inside the equations.
* No derivatives to code: the Jacobian is obtained automatically by finite differences of ``analog()``.
* Parameters carry units and descriptions and accept engineering prefixes (``"C=100nF"``).
* More than 130 built-in models: passive elements, controlled and independent sources, switches and relays, diodes, LED,
  thyristors, BJT, MOSFET, JFET, IGBT, op-amp, comparator, 555 timer, Laplace blocks, and digital and mixed-signal
  models (gates, flip-flops, counters, registers, ADC, DAC), and the Control blocks of the software (gain, integrator, PID, transfer functions, mathematical functions, sources).
* Digital pins (bit or bus) written in a Verilog-like ``digital()`` method, connected directly to analog parts.
* Hierarchical models built from other models with ``subcircuit()``.

Simulation
^^^^^^^^^^

* DC operating point and DC sweep of any parameter.
* Transient analysis: backward Euler or second-order BDF, fixed or adaptive time step.
* Small-signal AC analysis with complex results (Bode plots).
* Parametric sweep that repeats any analysis for a list of values.
* Robust convergence: limited Newton steps, time-step bisection and gmin stepping.

Results
^^^^^^^

* Results are NumPy arrays, ready for any post-processing.
* ``plot()`` draws transient, DC-sweep, AC and swept results with Matplotlib, and can save to a file.

General
^^^^^^^

* Pure Python 3, working on Linux, Windows and macOS (CPython and PyPy).
* Only two dependencies: NumPy and Matplotlib.
* Free software under the MIT license.
