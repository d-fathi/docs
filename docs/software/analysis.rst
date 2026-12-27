Running analyses and viewing results
====================================

An **analysis block** is placed in the schematic (analysis tool in the toolbar). It holds the settings of one
analysis, runs it with the ``pyams`` library, and draws the result inside the schematic with an interactive
Plotly plot. A circuit can contain several blocks.


.. figure:: img/analysis_block.png
   :width: 85%
   :align: center

   An AC analysis block: its properties are on the left (type, options, range, outputs), and its result is drawn
   in the schematic.

Types of analysis
-----------------

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Type
     - Settings
   * - **DC Sweep**
     - The parameter to sweep, with its start, stop and step values. Use the form ``Element.parameter``, for example ``V1.Vdc``.
   * - **Time Domain**
     - Start, step and stop times, for example ``0s``, ``3us`` and ``5ms``.
   * - **AC Analysis**
     - Start and stop frequencies, the number of points, and the scale (``dec``, ``oct`` or ``lin``). The sources that
       provide the stimulus are the ``ACVoltage`` and ``ACCurrent`` models.

The **DC operating point** is run from a probe (see below). The same analyses are described for Python scripts in
:doc:`../simulation`.

.. figure:: img/plot_tran.png
   :width: 70%
   :align: center

   A **time domain** analysis: the input and the output of a rectifier against time.

.. figure:: img/plot_dc.png
   :width: 70%
   :align: center

   A **DC sweep**: the characteristic curve of a Zener diode.

.. figure:: img/plot_ac.png
   :width: 60%
   :align: center

   An **AC analysis**: magnitude in dB (top) and phase in degrees (bottom) against the frequency.

Outputs and plots
-----------------

* **Y axis outputs:** add the signals to plot with **Add output**. The dialog lists the voltages of the nodes, the currents
  of the elements (``R1.I``) and the digital signals. Each output has its own colour.
* **X axis:** by default the sweep variable (time, frequency or swept parameter). In a DC sweep or a time domain analysis
  another signal can be used as the X axis, to draw a transfer curve or a phase-plane plot.
* **AC results** are drawn in dB and phase by default; the option ``func`` selects ``db & phase``, ``mag & phase``,
  ``db``, ``mag`` or ``phase``.
* The plots can be exported as **PNG** images. The plot dialog has the background choices of the application, a
  *Local theme* in the standalone application.

Second sweep
------------

With the option ``second_sweep`` enabled, the analysis is repeated for a list of values of a second
parameter (for example the value of a resistor), and the curves are drawn together.

Simulation options
------------------

The **Options** dialog of an analysis block (the *Edit* button of its properties) lists the options of the solver. Only
the values that differ from their default are saved. The dialog counts the changed values and has **Reset all**.

.. figure:: img/options_dialog.png
   :width: 80%
   :align: center

   The Options dialog: every option has its value, its default and a description.

.. list-table::
   :header-rows: 1
   :widths: 18 14 68

   * - Option
     - Default
     - Meaning
   * - ``reltol``
     - 1e-6
     - Relative Newton convergence tolerance
   * - ``vntol``
     - 1e-9
     - Absolute tolerance of node voltages (V)
   * - ``abstol``
     - 1e-12
     - Absolute tolerance of currents (A)
   * - ``gmin``
     - 1e-12
     - Small conductance from every node to ground (prevents floating nodes)
   * - ``maxiter``
     - 50
     - Maximum Newton iterations per point
   * - ``vlimit``
     - 1.0
     - Maximum change of a node voltage per step in damped mode
   * - ``progress``
     - False
     - Print a progress bar while the analysis runs
   * - ``uic``
     - False
     - Start the transient from a zero state without a DC operating point
   * - ``adaptive``
     - False
     - Automatic variable time step; ``step`` then only sets the spacing of the output points
   * - ``lte``, ``lte_abs``
     - 1e-4, 1e-6
     - Relative and absolute local-error tolerances (with ``adaptive``)
   * - ``max_step``
     - None
     - Largest internal step (with ``adaptive``); lower it if a pulse is shorter than the step
   * - ``order``
     - 1
     - 1 = backward Euler (robust), 2 = BDF2 (more accurate)
   * - ``func``
     - db & phase
     - How AC results are drawn
   * - ``second_sweep``
     - False
     - Use a second sweep

The meaning of each option is explained in :doc:`../options`.

.. _probes-op:

Probes and the operating point
------------------------------

The **probe** tool (**Z**, *Measure Voltage/Current*) puts a probe on a wire or on a part. A probe shows the name of
the signal, for example ``R1.I`` or ``Out1``, and is joined to the signal by a dashed line (red for a current).

* **Select signal** lists the signals of the real circuit.
* **OP ▶** runs the DC operating point of the circuit and writes the value of the signal of every probe
  (for example ``R1.I=215.1µA`` or ``Out1=5.2V``).
* During a :doc:`live simulation <live>`, the probe shows the changing value of its signal.

.. figure:: img/probes.png
   :width: 65%
   :align: center

   After **OP**, each probe shows its value: ``R1.I=25mA`` and ``out=2.5V``.

Digital signals
---------------

Digital signals (``dsignal`` of a model) are added from the same **Add output** dialog, marked with a violet marker.
In a time domain analysis they are drawn above the analog plot, in the style of a VHDL wave window, sharing the same time axis:

* a single bit is drawn as a step trace;
* a bus is drawn as hexagon segments with its value written inside; the value is hidden when the segment is too narrow
  and appears after a zoom, and the hover shows it in full;
* **Format** selects ``bit``, ``hex``, ``bin`` or ``dec`` for each output;
* **Logic threshold (V)** is one value (``1.5``) or a pair ``low,high`` (``1.0,3.0``); a bus whose bits lie in the band
  between the two is drawn in red, as unknown.


.. figure:: img/plot_digital.png
   :width: 80%
   :align: center

   Digital waveforms in the style of a wave viewer: single bits as steps, buses as hexagons with their value.

Notes
-----

An **HTML note** (**M**) next to the circuit can explain it, with formulas written in KaTeX. The demos use notes to
give the theory and the expected results.

Tips
----

* Run a time domain analysis with a step about one hundredth of the period of the fastest signal.
* Use ``adaptive`` when a circuit has very different time scales, and ``order`` 2 for oscillators and chaotic systems.
* Use the :doc:`live simulation <live>` when you want to *interact* with the circuit instead of reading a plot.
