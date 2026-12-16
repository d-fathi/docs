Comparator
==========

.. code-block:: python

    from pyams.models import Comparator

    X1 = Comparator("p", "n", "out")
    X1.setParams("Voh=5 Vol=0")

Terminals
---------

``Comparator(p, n, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Voh``
     - 5
     - V
     - High output level
   * - ``Vol``
     - 0
     - V
     - Low output level
   * - ``Vhys``
     - 0
     - V
     - Total hysteresis width
   * - ``Vos``
     - 0
     - V
     - Input offset voltage
   * - ``A``
     - 100000
     - –
     - Gain of the transition region
   * - ``Ro``
     - 50
     - Ω
     - Output resistance
   * - ``Tau``
     - 1e-08
     - s
     - Output time constant

Symbol
------

.. figure:: /_static/images/symbols/Comparator_symbol.svg
   :alt: Comparator symbol
   :align: center
   :width: 266px

   Comparator symbol as displayed in the PyAMS application.

Description
-----------

This class implements a voltage comparator: its output goes to the high level ``Voh`` when the differential input is positive and to the low level ``Vol`` when it is negative, with an optional built-in hysteresis.

Compared with the :doc:`OpAmp <OpAmp>` model, the two output levels are free (for example 0 and 5 V for a logic output) and the hysteresis is built in. With ``Vhys`` > 0 the output switches high when the input rises above +``Vhys``/2 and low when it falls below −``Vhys``/2. Between the two thresholds it keeps its last state, so a noisy or slowly varying input does not make the output chatter. The inputs ``p`` and ``n`` draw no current.

**Attributes**

* ``Vd`` (signal): Differential input between ``p`` and ``n``.
* ``Vo`` (signal): Output voltage, measured against ground.
* ``Io`` (signal): Output current from the output node to ground.
* ``Voh`` (param): High output level, default 5 V.
* ``Vol`` (param): Low output level, default 0 V.
* ``Vhys`` (param): Total width of the hysteresis, default 0 V (no hysteresis).
* ``Vos`` (param): Input offset voltage, default 0 V.
* ``A`` (param): Gain of the transition region, default 1e5. The output goes through its swing within :math:`V_h/A` of the threshold.
* ``Ro`` (param): Output resistance, default 50 Ω.
* ``Tau`` (param): Output time constant, that is the delay of the comparator, default 10 ns.

**Methods**

* ``analog()``: With :math:`V_{mid} = (V_{oh}+V_{ol})/2` and :math:`V_h = (V_{oh}-V_{ol})/2`, the offset is added to the input first:

  .. math::

     V_d' = V_d + V_{os}

  The threshold depends on the present state of the output:

  .. math::

     V_{th} = \begin{cases} +V_{hys}/2 & \text{output low} \\ -V_{hys}/2 & \text{output high} \end{cases}

  The target level is a smooth step between ``Vol`` and ``Voh``:

  .. math::

     V_{target} = V_{mid} + V_h \tanh\!\left(\frac{A\,(V_d' - V_{th})}{V_h}\right)

  and the output stage is a resistance with a time constant:

  .. math::

     I_o = \frac{V_o - V_{target}}{R_o} + \frac{\tau}{R_o}\,\frac{dV_o}{dt}

**Notes**

The state (low or high) changes only when a time point is accepted, never inside a Newton iteration. In a DC sweep it changes after each point, so a sweep up and then down draws the hysteresis loop.

The delay of the comparator is set by ``Tau``: the output reaches half of its swing about 0.7 Tau after the input crosses the threshold. A non-zero ``Tau`` is also what lets the solver follow the switching.

Used in the examples
--------------------

* :doc:`Comparator: hysteresis loop and RC relaxation oscillator </examples/comparator_demo>`

