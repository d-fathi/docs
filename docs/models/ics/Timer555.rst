555 Timer
=========

.. code-block:: python

    from pyams.models import Timer555

    X1 = Timer555("trig", "thres", "ctrl", "reset", "disch", "out", "vcc", "gnd")
    X1.setParams("Rdiv=5000 Vdrop=1.5")

Terminals
---------

``Timer555(trig, thres, ctrl, reset, disch, out, vcc, gnd)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Rdiv``
     - 5000
     - Ω
     - Divider resistor
   * - ``Vdrop``
     - 1.5
     - V
     - Output high drop below Vcc
   * - ``Vol``
     - 0.1
     - V
     - Output low level
   * - ``Rout``
     - 20
     - Ω
     - Output resistance
   * - ``Cout``
     - 1e-10
     - F
     - Output capacitance
   * - ``Rdis``
     - 10
     - Ω
     - Discharge transistor on resistance
   * - ``Roff``
     - 1e+10
     - Ω
     - Discharge transistor off resistance
   * - ``Vrst``
     - 0.7
     - V
     - Reset threshold

Symbol
------

.. figure:: /_static/images/symbols/Timer555_symbol.svg
   :alt: Timer 555 symbol
   :align: center
   :width: 336px

   Timer 555 symbol as displayed in the PyAMS application.

Description
-----------

This class implements the classic 555 timer, with its internal structure modelled: a three-resistor divider, two comparators, an SR flip-flop, a discharge transistor and an output stage.

.. list-table::
   :header-rows: 1

   * - Pin
     - Function
   * - ``trig``
     - Trigger input. When it falls below the lower reference (1/3 of Vcc) the flip-flop is set and the output goes high.
   * - ``thres``
     - Threshold input. When it rises above the upper reference (2/3 of Vcc) the flip-flop is reset and the output goes low.
   * - ``ctrl``
     - Control voltage: the node of the upper reference of the divider. Left open it sits at 2/3 of Vcc. Forcing a voltage on it moves both thresholds.
   * - ``reset``
     - Active-low reset. Below ``Vrst`` the output is forced low, whatever the other inputs do.
   * - ``disch``
     - Open-collector discharge pin, used to discharge the timing capacitor.
   * - ``out``
     - Output.
   * - ``vcc`` and ``gnd``
     - Supply pins.

**Internal structure**

Three equal resistors ``Rdiv`` (5 kΩ each) in series between ``vcc`` and ``gnd`` set the references. The upper reference is the voltage of the ``ctrl`` pin and the lower one is half of it:

.. math::

   V_{upper} = V_{ctrl} \approx \frac{2}{3} V_{cc}, \qquad V_{lower} = \frac{V_{ctrl}}{2} \approx \frac{1}{3} V_{cc}

The comparator inputs draw no current. The state of the flip-flop is decided as follows:

.. list-table::
   :header-rows: 1

   * - Condition
     - Effect
   * - ``reset`` < ``Vrst``
     - Output low (this condition has priority over the two below)
   * - ``thres`` > V(ctrl)
     - Flip-flop reset: output low
   * - ``trig`` < V(ctrl) / 2
     - Flip-flop set: output high
   * - none of them
     - The state is kept

The two states of the flip-flop control the output and the discharge transistor:

.. list-table::
   :header-rows: 1

   * - State
     - ``out``
     - ``disch``
   * - Set (Q = 1)
     - Vcc − ``Vdrop``
     - Transistor off (``Roff``, 10 GΩ)
   * - Reset (Q = 0)
     - ``Vol``
     - Transistor on: ``disch`` is connected to ``gnd`` through ``Rdis`` (10 Ω)

**Attributes**

* ``Rdiv`` (param): Value of each of the three divider resistors, default 5 kΩ.
* ``Vdrop`` (param): Voltage drop of the output below Vcc in the high state, default 1.5 V.
* ``Vol`` (param): Output voltage in the low state, default 0.1 V.
* ``Rout`` and ``Cout`` (param): Output resistance (20 Ω) and output capacitance (100 pF) of the output stage. Their product, 2 ns, is the edge time of the output.
* ``Rdis`` and ``Roff`` (param): On resistance (10 Ω) and off resistance (1e10 Ω) of the discharge transistor.
* ``Vrst`` (param): Reset threshold, default 0.7 V.

**Methods**

* ``analog()``: Compares the inputs with the references, updates the flip-flop and drives the output and the discharge pin. The output is a Thévenin stage:

  .. math::

     I_o = \frac{V_o - V_{target}}{R_{out}} + C_{out}\,\frac{dV_o}{dt}, \qquad
     V_{target} = \begin{cases} V_{cc} - V_{drop} & Q = 1 \\ V_{ol} & Q = 0 \end{cases}

  The supply current is only the current of the divider.

**Notes**

The state of the flip-flop changes only at accepted time points, so the timing error is at most one time step. Use a step well below the period or pulse width you want to measure (for example with the ``max_step`` option of the transient analysis).

For the usual circuits, with the thresholds at 1/3 and 2/3 of Vcc, the ideal timing is:

* *Monostable* (one resistor R and one capacitor C): pulse width :math:`T = R C \ln 3 \approx 1.1\,R C`.
* *Astable* (resistors R1 and R2 and capacitor C): :math:`t_{high} = (R_1+R_2)\,C \ln 2`, :math:`t_{low} = R_2\,C \ln 2`, frequency :math:`f \approx 1.44 / ((R_1 + 2R_2)\,C)`.

The finite on resistance of the discharge transistor and the low level ``Vol`` shift the measured values slightly from these ideal ones.

Used in the examples
--------------------

* :doc:`555 timer, astable multivibrator </examples/timer555_astable>`
* :doc:`555 timer, monostable (one-shot) </examples/timer555_monostable>`

