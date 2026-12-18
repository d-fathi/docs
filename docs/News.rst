News
====

PyAMS software 1.0.0
--------------------

* **Control library:** 43 block-diagram elements in volts (gain, integrator, derivative, sums, PID, transfer functions, mathematical functions, delay, sample and hold, converters and sources). See :doc:`models/control/index`.
* **Formula element:** LaTeX formulas in circuits and symbols.
* Probe **OP Run** now shows the voltage of every element.

PyAMS software 0.9.0
--------------------

* **Python Manager** (**Tools > Python Manager...**): install a private Python and its packages, with a fallback for pip when an antivirus or a proxy breaks the connection.
* **New layout:** one icon row above the tabs and the side panels docked on the left. See :doc:`software/interface`.
* The description panel opens automatically when a circuit or a symbol is displayed.

See :doc:`software/index` for the guide of the software and :doc:`software/versions` for its history.

PyAMS 0.8 and 0.7: software and library
---------------------------------------

* **Digital models and logic waveforms:** gates, latches, flip-flops, counters, registers, converters, buses and a logic waveform viewer. See :doc:`models/digital/index`.
* **Hierarchical models** with ``subcircuit()`` and the ``live()`` method for the live simulation. See :doc:`modeling`.
* **Probes** with live values and an operating point. **Open Python Model** from the schematic.

PyAMS 0.3.0
-----------

Version 0.3.0 brings a new solver core and many new elements:

* **AC analysis** (small signal): ``circuit.analysis(mode="ac", start=f1, stop=f2, step=N)``
  returns the complex transfer function of every node.
* **DC sweep** of any parameter: ``analysis(mode="dc", param="V1.Vdc", start=0, stop=5, step=0.1)``.
* **Parametric sweep**: ``circuit.sweep(param="R1.R", list=[...])`` repeats any analysis for several values.
* **Better transient solver**: second-order integration (``order=2``) and an adaptive time step (``adaptive=True``).
* **New models**: ``Conductor`` (with temperature and self-heating), ``Thyristor``, ``Diac``, ``UJT``,
  ``TunnelDiode``, ``IGBT``, ``JFET``, ``MOSFET4``, ``Timer555``, ``Comparator``, ``TransmissionLine``,
  ``Transformer``, ``ExpVoltage``/``ExpCurrent`` and ``PWLVoltage``/``PWLCurrent`` sources.
* **New documentation** with a page for every model and 40 ready-to-run examples.

See :doc:`release_history` for the complete list of versions.
