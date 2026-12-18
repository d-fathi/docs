Hysteresis
==========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Hysteresis

    X1 = Hysteresis("inp", "out")
    X1.setParams("Von=0.5 Voff=-0.5")

Terminals
---------

``Hysteresis(inp, out)``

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
     - 1.0
     - V
     - High output level
   * - ``Vol``
     - -1.0
     - V
     - Low output level
   * - ``Von``
     - 0.5
     - V
     - Upper switching threshold
   * - ``Voff``
     - -0.5
     - V
     - Lower switching threshold
   * - ``A``
     - 100000.0
     - –
     - Gain of the transition region (from the Comparator)
   * - ``Ro``
     - 50.0
     - Ω
     - Output resistance (from the Comparator)
   * - ``Tau``
     - 1e-08
     - s
     - Output time constant, the delay (from the Comparator)

The symbol of the application sets ``Von=0.5 Voff=-0.5``.

Symbol
------

.. figure:: /_static/images/symbols/Hysteresis_symbol.svg
   :alt: Hysteresis symbol
   :align: center
   :width: 219px

   Hysteresis symbol as displayed in the PyAMS application.

Description
-----------

This class implements a relay with hysteresis, also called a Schmitt trigger. The output goes to ``Voh`` when the input rises above ``Von`` and to ``Vol`` when the input falls below ``Voff``. Between the two thresholds it keeps its last state.

It is a :doc:`Comparator </models/ics/Comparator>` whose offset and hysteresis are set from the two thresholds:

.. math::

   V_{os} = -\frac{V_{on} + V_{off}}{2}, \qquad V_{hys} = V_{on} - V_{off}

The output is smoothed by the time constant ``Tau`` of the comparator. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage. The other input of the comparator is connected to ground.
* ``Von`` (param): Upper switching threshold in V, default 0.5.
* ``Voff`` (param): Lower switching threshold in V, default -0.5.
* ``Voh`` (param): Output when high in V, default 1.
* ``Vol`` (param): Output when low in V, default -1.
* ``A``, ``Ro`` and ``Tau`` (param): Gain of the transition, output resistance and output time constant of the comparator.

**Methods**

* ``analog()``: Computes ``Vos`` and ``Vhys`` from ``Von`` and ``Voff``, then runs the analog equations of the comparator.

The state changes only at accepted time points. In a DC sweep it changes after each point, so a sweep up and then down draws the hysteresis loop.

Source Code
-----------

.. code-block:: python

    from bisect import bisect_right
    from pyams.lib import signal, param, model
    from pyams.lib import voltage
    from pyams.lib import ddt, accepting, time
    from pyams.models.Comparator import Comparator


    class Hysteresis(Comparator):
        """
        Relay with hysteresis (Schmitt trigger), in volts: the output goes to Voh
        when the input rises above Von and to Vol when it falls below Voff; in
        between it keeps its last state.  It is a Comparator whose threshold and
        hysteresis are set from Von and Voff (the output is smoothed by Tau).

        Terminals: Hysteresis(inp, out).

        Attributes:
            Von  (param): upper switching threshold, V (default 0.5).
            Voff (param): lower switching threshold, V (default -0.5).
            Voh  (param): output when high, V (default 1).
            Vol  (param): output when low, V (default -1).
        plus the output parameters of the Comparator (Ro, Tau, A).
        """
        def __init__(self, inp, out):
            super().__init__(inp, '0', out)
            self.Voh = param(1.0, 'V', 'High output level')
            self.Vol = param(-1.0, 'V', 'Low output level')
            self.Von = param(0.5, 'V', 'Upper switching threshold')
            self.Voff = param(-0.5, 'V', 'Lower switching threshold')

        def analog(self):
            self.Vos = -0.5 * (float(self.Von) + float(self.Voff))
            self.Vhys = float(self.Von) - float(self.Voff)
            super().analog()
