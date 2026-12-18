Step
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Step

    X1 = Step("out")
    X1.setParams("V0=0 V1=1")

Terminals
---------

``Step(out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``V0``
     - 0.0
     - V
     - Value before the step
   * - ``V1``
     - 1.0
     - V
     - Value after the step
   * - ``Td``
     - 0.0
     - s
     - Time of the step
   * - ``Tr``
     - 0.0
     - s
     - Rise time

The symbol of the application sets ``V0=0 V1=1``.

Symbol
------

.. figure:: /_static/images/symbols/Step_symbol.svg
   :alt: Step symbol
   :align: center
   :width: 180px

   Step symbol as displayed in the PyAMS application.

Description
-----------

This class implements a step source. The output is ``V0`` until the time ``Td``, then it goes to ``V1`` in the rise time ``Tr``:

.. math::

   V_{out} = \begin{cases} V_0 & t \le T_d \\ V_0 + (V_1 - V_0)\dfrac{t - T_d}{T_r} & T_d < t < T_d + T_r \\ V_1 & t \ge T_d + T_r \end{cases}

With ``Tr`` = 0 the step is an ideal jump. The output is a voltage source against the ground.

**Attributes**

* ``V`` (signal): Output voltage.
* ``V0`` (param): Value before the step in V, default 0.
* ``V1`` (param): Value after the step in V, default 1.
* ``Td`` (param): Time of the step in s, default 0.
* ``Tr`` (param): Rise time in s, default 0 (ideal jump).

**Methods**

* ``analog()``: Adds the value of the formula above, at the present time, to the output.

It is the usual input to test the response of a transfer function or of a closed loop.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model, time
    from pyams.lib import voltage


    class Step(model):
        """
        Step source, in volts (output against the ground):

            Vout = V0                       for t <= Td
            Vout = V0 -> V1, linearly       for Td < t < Td + Tr
            Vout = V1                       for t >= Td + Tr

        Terminal: Step(out).

        Attributes:
            V0 (param): value before the step, V (default 0).
            V1 (param): value after the step, V (default 1).
            Td (param): time of the step, s (default 0).
            Tr (param): rise time, s (default 0 = ideal jump).
        """
        def __init__(self, out):
            self.V = signal('out', voltage, out, '0')

            self.V0 = param(0.0, 'V', 'Value before the step')
            self.V1 = param(1.0, 'V', 'Value after the step')
            self.Td = param(0.0, 's', 'Time of the step')
            self.Tr = param(0.0, 's', 'Rise time')

        def analog(self):
            t = float(time)
            if t <= self.Td:
                self.V += self.V0
            elif t >= self.Td + self.Tr:
                self.V += self.V1
            else:
                self.V += self.V0 + (self.V1 - self.V0) * (t - self.Td) / self.Tr
