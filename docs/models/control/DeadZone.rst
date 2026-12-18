DeadZone
========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import DeadZone

    X1 = DeadZone("inp", "out")
    X1.setParams("Vmin=-0.5 Vmax=0.5")

Terminals
---------

``DeadZone(inp, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vmin``
     - -0.5
     - V
     - Lower edge of the dead zone
   * - ``Vmax``
     - 0.5
     - V
     - Upper edge of the dead zone

The symbol of the application sets ``Vmin=-0.5 Vmax=0.5``.

Symbol
------

.. figure:: /_static/images/symbols/DeadZone_symbol.svg
   :alt: DeadZone symbol
   :align: center
   :width: 219px

   DeadZone symbol as displayed in the PyAMS application.

Description
-----------

This class implements a dead zone block: the output is zero inside the zone and follows the input, shifted by the edge, outside of it.

.. math::

   V_{out} = \begin{cases} V_{in} - V_{max} & V_{in} > V_{max} \\ V_{in} - V_{min} & V_{in} < V_{min} \\ 0 & \text{otherwise} \end{cases}

In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``Vmin`` (param): Lower edge of the zone in V, default -0.5.
* ``Vmax`` (param): Upper edge of the zone in V, default 0.5.

**Methods**

* ``analog()``: Adds the value of the formula above to the output.

Source Code
-----------

.. code-block:: python

    from math import tanh
    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class DeadZone(model):
        """
        Dead zone block, in volts: the output is zero inside the zone and follows
        the input (shifted by the edge) outside of it.

            Vout = Vin - Vmax   if Vin > Vmax
            Vout = Vin - Vmin   if Vin < Vmin
            Vout = 0            otherwise

        Terminals: DeadZone(inp, out).

        Attributes:
            Vmin (param): lower edge of the zone, V (default -0.5).
            Vmax (param): upper edge of the zone, V (default 0.5).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Vmin = param(-0.5, 'V', 'Lower edge of the dead zone')
            self.Vmax = param(0.5, 'V', 'Upper edge of the dead zone')

        def analog(self):
            x = float(self.Vin)
            if x > self.Vmax:
                self.Vout += x - self.Vmax
            elif x < self.Vmin:
                self.Vout += x - self.Vmin
