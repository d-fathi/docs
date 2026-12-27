Versions
========

PyAMS software and the PyAMS library
------------------------------------

The software contains its own copy of the ``pyams`` library, so its models are the models of that copy.
Since 0.3.0 the library (``pip install pyams-lib``) and the software have been released with the same version
numbers (0.3.0 to 0.8.0; see :doc:`../release_history`). The software 1.1.0 contains the library as of
22 December 2026, and ``pyams-lib`` 0.8.1 is the last version on PyPI, so the software can have models that the PyPI package
does not have: see the note on the page of each model.

Software history
----------------

The complete list is in ``CHANGELOG.md`` of the repository https://github.com/d-fathi/PyAMS.

.. list-table::
   :header-rows: 1
   :widths: 12 16 72

   * - Version
     - Date
     - Main changes
   * - 1.2.0
     - in development
     - Editing the circuit while the :doc:`live simulation <live>` runs; **Current flow** option (animated dots); ``on_step`` callback and ``circuit.set()`` in the transient analysis; sharp Live Scope after zooming the page.
   * - 1.1.0
     - 2026-12-22
     - Seven new Control-blocks demos (Chua, Lorenz, Van der Pol, DC motor with PID, SIR, Lotka-Volterra, Thermostat); simulation option ``order`` 2 in the oscillator demos; examples open as unmodified copies; HTML box that reflows when narrow; better code editor colours; AC plot axis titles.
   * - 1.0.0
     - 2026-12-18
     - Control library of block-diagram symbols (43 elements, see :doc:`/models/control/index`); Formula element (LaTeX) for circuits and symbols; probe OP Run fixed.
   * - 0.9.0
     - 2026-12-11
     - Python Manager; icon row and docked panels; description panel opens automatically; Support link.
   * - 0.8.0
     - 2026-12-02
     - Open Python Model; LED glow; demos Chua with op-amps, 555 monostable, UJT oscillator.
   * - 0.7.0
     - 2026-11-27
     - Probes with live values and OP; popup menu of the schematic; new copy / paste.
   * - 0.6.0
     - 2026-11-25
     - Digital design and logic waveforms; buses; ADC and DAC; Timer 555, Comparator, LED symbols.
   * - 0.5.0
     - 2026-11-19
     - Switches and relays; Zener, tunnel diode and diode bridge symbols; better wire editing.
   * - 0.4.0
     - 2026-11-13
     - Live simulation and live widgets.
   * - 0.3.1
     - 2026-11-07
     - All analyses run through the native PyAMS engine; new demos; KaTeX formulas in notes; project symbols in the symbols panel.
   * - 0.3.0
     - 2026-10-30
     - PyAMS extension for VS Code; updated software, library, models and documentation.

Details of each release
-----------------------

1.2.0 (in development)
~~~~~~~~~~~~~~~~~~~~~~

* **Editing during the live simulation.** Moving wires or parts changes nothing. A changed parameter (for example
  ``R``) is sent to the running Python session and the time and the state go on. A changed structure (an element
  added or deleted, a wire connected or disconnected, another model) shows *Circuit changed* with a **Restart now**
  button and restarts after 2 s.
* **Current flow** option in the Live panel: dots show the direction (conventional current) and the relative size of
  the current in every wire and pin; they slow down as the current falls and stop below 1 µA. Saved with the circuit.
* ``on_step`` callback of the transient analysis: ``circuit.analysis(mode='tran', ..., on_step=fn)`` calls
  ``fn(t, v, circuit)`` after every accepted step; ``circuit.set("Element.Parameter", value)`` changes a parameter
  and ``"stop"`` ends the run.
* Fixed: the Live Scope was blurry after zooming the page.

1.1.0 (2026-12-22)
~~~~~~~~~~~~~~~~~~

* New demos built with Control blocks: Lotka-Volterra, SIR, Thermostat, DC Motor Speed Control (PID), Van der Pol,
  Lorenz and Chua.
* ``order = 2`` in the Chua, Lorenz, Van der Pol and Lotka-Volterra demos: the same shape with a step 2 to 10 times
  larger and files 2 to 3 times smaller. The default stays ``order = 1``.
* Examples opened from the Start Page are not shown as modified.
* HTML box: narrow boxes reflow, the edit button works on a new box. HTML/CSS editor: new colours and a visible cursor.
* AC plot: axes titled *Magnitude [dB]* and *Phase [deg]*.
* Fixed: selection box of the Port and VCC Power symbols; a new circuit that opened in symbol mode.

1.0.0 (2026-12-18)
~~~~~~~~~~~~~~~~~~

* **Formula** element (key **F**): LaTeX drawn with KaTeX, offline, in circuits and symbols.
* **Control** library in three lists (Control, Control/Math, Control/Source) with their Python models, and eight demos.
* Fixed: a probe on the voltage of an element (``R1.V``) showed no value in *Probe OP Run*.

0.9.0 (2026-12-11)
~~~~~~~~~~~~~~~~~~

* **Python Manager** (Tools menu): download and use a private Python, and manage packages with pip.
* One icon row above the tabs; docked panels on the left; icons enabled only when they apply.
* Support PyAMS link in the Help menu, the Start page and the About window.

0.8.0 (2026-12-02)
~~~~~~~~~~~~~~~~~~

* *Open Python Model* in the popup menu of the schematic.
* LED symbols glow while current flows; any symbol can glow with a live polygon.
* New demos: Chua's circuit with op-amps, UJT relaxation oscillator, 555 monostable.

0.7.0 (2026-11-27)
~~~~~~~~~~~~~~~~~~

* Probes show live values; **Probe OP** writes the operating point on every probe.
* Own popup menu (Cut, Copy, Paste, Rotate, Flip); pasted items follow the pointer.
* Fixed: wires detached after Rotate or Flip; the Select Model dialog on very large folders.

0.6.0 (2026-11-25)
~~~~~~~~~~~~~~~~~~

* Logic waveform viewer, digital symbols and gates, buses (``D[0:7]``), ADC and DAC models and symbols.
* Timer 555, Comparator and LED symbols; oscillator demos (Hartley, Colpitts, relaxation).
* Net name label on wires; Step and Speed saved in the circuit.

0.5.0 (2026-11-19)
~~~~~~~~~~~~~~~~~~

* Relay and switch symbols and models (SPST, SPDT, voltage and current controlled); two live RC demos.
* Zener and tunnel diode symbols with demos; ``DiodeBridge`` model.
* Better wire editing: the wire tool stays active, wires follow moved parts, collinear wires are merged.

0.4.0 (2026-11-13)
~~~~~~~~~~~~~~~~~~

* **Live simulation** with Python: switches, buttons, sliders, LEDs, gauges, bars and scopes; optional ``live()`` hook
  in a model.

0.3.1 (2026-11-07)
~~~~~~~~~~~~~~~~~~

* All analyses run through the native PyAMS engine; new demos (half-wave rectifier, common-emitter and inverting
  amplifiers, DIAC oscillator, RLC band-pass); KaTeX in HTML notes; project ``.sym`` files in the symbols panel.

0.3.0 (2026-10-30)
~~~~~~~~~~~~~~~~~~

* First release of the PyAMS extension for VS Code, with the software, library, models and documentation.

Models that are in the software but not yet on PyPI
---------------------------------------------------

These models are in the library of the software 0.9.0 and were not in ``pyams-lib`` 0.8.1 when this page was written:

``LED``, ``Gates3`` (``AND3``, ``OR3``, ``NAND3``, ``NOR3``), ``SwitchI``, ``SwitchSPST``, ``SwitchSPDT``,
``ADC_analog``, ``ADC_clocked``, ``DAC_analog``, ``DAC_clocked``. ``Switch``, ``SwitchV`` and ``Relay`` were also changed.

The software 1.0.0 adds the 43 models of the Control library (see :doc:`/models/control/index`): ``Gain``, ``Integrator``,
``Derivative``, ``Sum``, ``Sum3``, ``Saturation``, ``TF1``, ``TF2``, ``PID``, ``DeadZone``, ``Delay``, ``RateLimiter``,
``SampleHold``, ``Hysteresis``, ``I2V``, ``V2I``, ``Mul``, ``Mul3``, ``Division``, ``Pow``, ``Exp``, ``Log``, ``Log10``,
``Sin``, ``Cos``, ``Tan``, ``Atan``, ``Tanh``, ``Sqrt``, ``Abs``, ``Sign``, ``Min``, ``Max``, ``Step``, ``Ramp``,
``Constant``, ``Time``, ``Sine``, ``Cosine``, ``Square``, ``Sawtooth``, ``Triangle`` and ``TanhStep``.
