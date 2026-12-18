PID
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import PID

    X1 = PID("inp", "out")
    X1.setParams("Kp=1 Ki=0 Kd=0")

Terminals
---------

``PID(inp, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Kp``
     - 1.0
     - V/V
     - Proportional gain
   * - ``Ki``
     - 0.0
     - 1/s
     - Integral gain
   * - ``Kd``
     - 0.0
     - s
     - Derivative gain

The symbol of the application sets ``Kp=1 Ki=0 Kd=0``.

Symbol
------

.. figure:: /_static/images/symbols/PID_symbol.svg
   :alt: PID symbol
   :align: center
   :width: 264px

   PID symbol as displayed in the PyAMS application.

Description
-----------

This class implements a PID controller. Its input is the error and its output is the command:

.. math::

   V_{out} = K_p\, e + K_i \int e\, dt + K_d \frac{de}{dt}

with :math:`e = V_{in}`. The three terms are the proportional, the integral and the derivative actions. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

The derivative is not filtered: a noisy or stepped input gives large spikes.

**Attributes**

* ``Vin`` (signal): Input voltage, the error.
* ``Vout`` (signal): Output voltage.
* ``Kp`` (param): Proportional gain in V/V, default 1.
* ``Ki`` (param): Integral gain in 1/s, default 0.
* ``Kd`` (param): Derivative gain in s, default 0.

**Methods**

* ``analog()``: Computes the integral (starting from 0) and the derivative of the input and adds the weighted sum to the output.

Use it with a :doc:`Sum` that subtracts the measured output from the reference to close a loop.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model, idt, ddt
    from pyams.lib import voltage


    class PID(model):
        """
        PID controller of a block diagram, in volts (the input is the error):

            Vout = Kp*e + Ki * integral(e dt) + Kd * de/dt

        The input draws no current; the output is an ideal voltage source.  The
        derivative is not filtered: a noisy or stepped input gives large spikes.

        Terminals: PID(inp, out).

        Attributes:
            Kp (param): proportional gain, V/V (default 1).
            Ki (param): integral gain, 1/s (default 0).
            Kd (param): derivative gain, s (default 0).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Kp = param(1.0, 'V/V', 'Proportional gain')
            self.Ki = param(0.0, '1/s', 'Integral gain')
            self.Kd = param(0.0, 's', 'Derivative gain')

        def analog(self):
            integral = idt(self.Vin, 0.0)       # idt/ddt are always called
            derivative = ddt(self.Vin)
            self.Vout += self.Kp * self.Vin + self.Ki * integral + self.Kd * derivative
