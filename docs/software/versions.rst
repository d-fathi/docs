Versions
========

PyAMS software and the PyAMS library
------------------------------------

The software contains its own copy of the ``pyams`` library, so its models are the models of that copy.
Since 0.3.0 the library (``pip install pyams-lib``) and the software have been released with the same version
numbers (0.3.0 to 0.8.0; see :doc:`../release_history`). The software 1.0.0 contains the library as of
18 December 2026, and ``pyams-lib`` 0.8.1 is the last version on PyPI, so the software can have models that the PyPI package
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
