Sign
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Sign

    X1 = Sign("inp", "out")
    X1.setParams("Vh=1")

Terminals
---------

``Sign(inp, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vh``
     - 1.0
     - V
     - Output amplitude
   * - ``Eps``
     - 0.001
     - V
     - Width of the transition around zero

The symbol of the application sets ``Vh=1``.

Symbol
------

.. figure:: /_static/images/symbols/Sign_symbol.svg
   :alt: Sign symbol
   :align: center
   :width: 219px

   Sign symbol as displayed in the PyAMS application.

Description
-----------

This class implements a sign block. It uses a hyperbolic tangent with a small width, which is the sign function with a short smooth transition around zero:

.. math::

   V_{out} = V_h \tanh\!\left(\frac{V_{in}}{\varepsilon}\right)

The output is :math:`-V_h` for a negative input, :math:`+V_h` for a positive input and 0 for a zero input. A perfectly sharp sign is hard for the solver, so the transition has a width of about ``Eps``. With ``Eps`` = 0 or less the block gives the exact sign. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``Vh`` (param): Output amplitude in V, default 1.
* ``Eps`` (param): Width of the transition around zero in V, default 1 mV.

**Methods**

* ``analog()``: Adds :math:`V_h \tanh(V_{in}/\varepsilon)` to the output, or the exact sign if ``Eps`` <= 0.

Source Code
-----------

.. code-block:: python

    from math import tanh
    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Sign(model):
        """
        Sign block, in volts:  Vout = Vh * tanh(Vin / Eps)

        With a small Eps this is the sign function (-Vh, 0 or +Vh) with a short
        smooth transition of width about Eps around zero; a perfectly sharp sign
        is hard for the solver.  Eps <= 0 gives the exact sign.

        Terminals: Sign(inp, out).

        Attributes:
            Vh  (param): output amplitude, V (default 1).
            Eps (param): width of the transition around zero, V (default 1 mV).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Vh = param(1.0, 'V', 'Output amplitude')
            self.Eps = param(1e-3, 'V', 'Width of the transition around zero')

        def analog(self):
            x = float(self.Vin)
            if self.Eps > 0:
                self.Vout += self.Vh * tanh(x / self.Eps)
            else:
                self.Vout += self.Vh * ((x > 0) - (x < 0))
