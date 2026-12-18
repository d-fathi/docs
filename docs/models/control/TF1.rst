TF1
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import TF1

    X1 = TF1("inp", "out")
    X1.setParams("K=1 tau=1ms")

Terminals
---------

``TF1(inp, out)``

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
     - V/V
     - DC gain
   * - ``tau``
     - 0.001
     - s
     - Time constant
   * - ``Ic``
     - 0.0
     - V
     - Initial value of the output

The symbol of the application sets ``K=1 tau=1ms``.

Symbol
------

.. figure:: /_static/images/symbols/TF1_symbol.svg
   :alt: TF1 symbol
   :align: center
   :width: 234px

   TF1 symbol as displayed in the PyAMS application.

Description
-----------

This class implements a first-order transfer function:

.. math::

   \frac{V_{out}}{V_{in}} = \frac{K}{1 + \tau s}

It is the response of a low-pass filter: for a step of height :math:`V_1` the output goes to :math:`K V_1` with the time constant :math:`\tau`. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``Vy`` (signal): The output node, read back by the model.
* ``K`` (param): DC gain in V/V, default 1.
* ``tau`` (param): Time constant in s, default 1 ms.
* ``Ic`` (param): Initial value of the output in V, default 0.

**Methods**

* ``analog()``: Writes the equation of the block as an integral:

  .. math::

     V_{out} = I_c + \int \frac{K\,V_{in} - V_{out}}{\tau}\, dt

**Notes**

The output is read back from its own node, so the accuracy follows the simulation step: take a step much smaller than ``tau``.

Source Code
-----------

.. code-block:: python

    from math import sqrt
    from pyams.lib import signal, param, model, idt
    from pyams.lib import voltage


    class TF1(model):
        """
        Transfer function of the first order, in volts:

            Vout / Vin = K / (1 + tau*s)

        The input draws no current; the output is an ideal voltage source (against
        the ground).  The output is read back from its own node, so the accuracy
        follows the simulation step: take a step much smaller than tau.

        Terminals: TF1(inp, out).

        Attributes:
            Vin  (signal): input voltage, inp to ground (no current).
            Vout (signal): output voltage, out to ground.
            K   (param): DC gain, V/V (default 1).
            tau (param): time constant, s (default 1 ms).
            Ic  (param): initial value of the output, V (default 0).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')
            self.Vy = signal('in', voltage, out, '0')      # the output node (read back)

            self.K = param(1.0, 'V/V', 'DC gain')
            self.tau = param(1e-3, 's', 'Time constant')
            self.Ic = param(0.0, 'V', 'Initial value of the output')

        def analog(self):
            self.Vout += idt((self.K * self.Vin - self.Vy) / self.tau, self.Ic)
