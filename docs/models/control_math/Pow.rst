Pow
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Pow

    X1 = Pow("inp", "out")
    X1.setParams("n=2 K=1")

Terminals
---------

``Pow(inp, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``n``
     - 2.0
     - –
     - Exponent
   * - ``K``
     - 1.0
     - –
     - Scale factor

The symbol of the application sets ``n=2 K=1``.

Symbol
------

.. figure:: /_static/images/symbols/Pow_symbol.svg
   :alt: Pow symbol
   :align: center
   :width: 219px

   Pow symbol as displayed in the PyAMS application.

Description
-----------

This class implements a power block:

.. math::

   V_{out} = K \, V_{in}^{\,n}

For a negative input and a non-integer ``n`` the input is taken as 0, so there is no complex result. For a zero input and a negative ``n`` the input is taken as :math:`10^{-12}`. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``n`` (param): Exponent, default 2.
* ``K`` (param): Scale factor, default 1.

**Methods**

* ``analog()``: Adds :math:`K\,V_{in}^{\,n}` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Pow(model):
        """
        Power block, in volts:

            Vout = K * Vin ** n

        For a negative input and a non-integer n the input is taken as 0 (no
        complex result).

        Terminals: Pow(inp, out).

        Attributes:
            n (param): exponent (default 2).
            K (param): scale factor (default 1).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.n = param(2.0, '', 'Exponent')
            self.K = param(1.0, '', 'Scale factor')

        def analog(self):
            x = float(self.Vin)
            n = float(self.n)
            if x < 0 and n != int(n):
                x = 0.0
            if x == 0 and n < 0:
                x = 1e-12
            self.Vout += self.K * x ** n
