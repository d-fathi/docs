Saturation
==========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Saturation

    X1 = Saturation("inp", "out")
    X1.setParams("Vmin=-1 Vmax=1")

Terminals
---------

``Saturation(inp, out)``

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
     - -1.0
     - V
     - Lower limit
   * - ``Vmax``
     - 1.0
     - V
     - Upper limit

The symbol of the application sets ``Vmin=-1 Vmax=1``.

Symbol
------

.. figure:: /_static/images/symbols/Saturation_symbol.svg
   :alt: Saturation symbol
   :align: center
   :width: 219px

   Saturation symbol as displayed in the PyAMS application.

Description
-----------

This class implements a saturation block (limiter): the output follows the input inside the range ``Vmin`` to ``Vmax`` and is held at the limit outside of it.

.. math::

   V_{out} = \min\big(\max(V_{in}, V_{min}),\, V_{max}\big)

In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``Vmin`` (param): Lower limit in V, default -1.
* ``Vmax`` (param): Upper limit in V, default 1.

**Methods**

* ``analog()``: Adds the limited input to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Saturation(model):
        """
        Saturation (limiter) block, in volts:

            Vout = min(max(Vin, Vmin), Vmax)

        Terminals: Saturation(inp, out).

        Attributes:
            Vmin (param): lower limit, V (default -1).
            Vmax (param): upper limit, V (default 1).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Vmin = param(-1.0, 'V', 'Lower limit')
            self.Vmax = param(1.0, 'V', 'Upper limit')

        def analog(self):
            self.Vout += min(max(float(self.Vin), self.Vmin), self.Vmax)
