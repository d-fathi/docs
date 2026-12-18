Tanh
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Tanh

    X1 = Tanh("inp", "out")
    X1.setParams("K=1")

Terminals
---------

``Tanh(inp, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``K``
     - 1.0
     - V
     - Scale factor of the output

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/Tanh_symbol.svg
   :alt: Tanh symbol
   :align: center
   :width: 264px

   Tanh symbol as displayed in the PyAMS application.

Description
-----------

This class implements a function block: the output is the function of the input, multiplied by a scale factor.

.. math::

   V_{out} = K \, \tanh V_{in}

In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``K`` (param): Scale factor of the output in V, default 1.

**Methods**

* ``analog()``: Adds :math:`K\,f(V_{in})` to the output.

The output is limited to the range :math:`-K` to :math:`K`; it is a smooth saturation.

Source Code
-----------

.. code-block:: python

    from math import exp, log, log10, sin, cos, tan, sqrt, atan, tanh
    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class _Function(model):
        """
        Base of the function blocks:  Vout = K * f(Vin)  (volts, no input current,
        the output is an ideal voltage source against the ground).

        Terminals: Block(inp, out).

        Attributes:
            Vin  (signal): input voltage, inp to ground (no current).
            Vout (signal): output voltage, out to ground.
            K (param): scale factor of the output (default 1).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, 'V', 'Scale factor of the output')

        def analog(self):
            self.Vout += self.K * self.f(self.Vin)


    class Tanh(_Function):
        """Vout = K * tanh(Vin)."""
        def f(self, x):
            return tanh(x)
