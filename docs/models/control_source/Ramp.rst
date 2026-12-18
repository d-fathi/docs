Ramp
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Ramp

    X1 = Ramp("out")
    X1.setParams("Slope=1000")

Terminals
---------

``Ramp(out)``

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
     - Value before the ramp
   * - ``Slope``
     - 1000.0
     - V/s
     - Slope
   * - ``Td``
     - 0.0
     - s
     - Start time

The symbol of the application sets ``Slope=1000``.

Symbol
------

.. figure:: /_static/images/symbols/Ramp_symbol.svg
   :alt: Ramp symbol
   :align: center
   :width: 180px

   Ramp symbol as displayed in the PyAMS application.

Description
-----------

This class implements a ramp source. The output is ``V0`` until the time ``Td``, then it increases linearly:

.. math::

   V_{out} = \begin{cases} V_0 & t \le T_d \\ V_0 + S\,(t - T_d) & t > T_d \end{cases}

with :math:`S` = ``Slope``. The output is a voltage source against the ground.

**Attributes**

* ``V`` (signal): Output voltage.
* ``V0`` (param): Value before the ramp in V, default 0.
* ``Slope`` (param): Slope in V/s, default 1000.
* ``Td`` (param): Start time in s, default 0.

**Methods**

* ``analog()``: Adds the value of the formula above, at the present time, to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model, time
    from pyams.lib import voltage


    class Ramp(model):
        """
        Ramp source, in volts (output against the ground):

            Vout = V0                          for t <= Td
            Vout = V0 + Slope * (t - Td)       for t > Td

        Terminal: Ramp(out).

        Attributes:
            V0    (param): value before the ramp, V (default 0).
            Slope (param): slope, V/s (default 1000).
            Td    (param): start time, s (default 0).
        """
        def __init__(self, out):
            self.V = signal('out', voltage, out, '0')

            self.V0 = param(0.0, 'V', 'Value before the ramp')
            self.Slope = param(1000.0, 'V/s', 'Slope')
            self.Td = param(0.0, 's', 'Start time')

        def analog(self):
            t = float(time)
            self.V += self.V0 + (self.Slope * (t - self.Td) if t > self.Td else 0.0)
