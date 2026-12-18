RateLimiter
===========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import RateLimiter

    X1 = RateLimiter("inp", "out")
    X1.setParams("Rise=1000 Fall=1000")

Terminals
---------

``RateLimiter(inp, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Rise``
     - 1000.0
     - V/s
     - Maximum rising slope
   * - ``Fall``
     - 1000.0
     - V/s
     - Maximum falling slope

The symbol of the application sets ``Rise=1000 Fall=1000``.

Symbol
------

.. figure:: /_static/images/symbols/RateLimiter_symbol.svg
   :alt: RateLimiter symbol
   :align: center
   :width: 219px

   RateLimiter symbol as displayed in the PyAMS application.

Description
-----------

This class implements a rate limiter (slew rate limit). The output follows the input, but its slope is limited to ``Rise`` when going up and to ``Fall`` when going down:

.. math::

   y_{n} = y_{n-1} + \max\!\big(-F\,\Delta t,\ \min(R\,\Delta t,\ V_{in} - y_{n-1})\big)

with :math:`R` = ``Rise``, :math:`F` = ``Fall`` and :math:`\Delta t` the time step. A fast step at the input becomes a ramp at the output. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``Rise`` (param): Maximum rising slope in V/s, default 1000.
* ``Fall`` (param): Maximum falling slope in V/s, default 1000. It is a positive number.

**Methods**

* ``analog()``: At each accepted time point it stores the limited output; between points it computes the limited value from the last stored one.

Source Code
-----------

.. code-block:: python

    from bisect import bisect_right
    from pyams.lib import signal, param, model
    from pyams.lib import voltage
    from pyams.lib import ddt, accepting, time
    from pyams.models.Comparator import Comparator


    class RateLimiter(model):
        """
        Rate limiter (slew rate), in volts: the output follows the input but its
        slope is limited to +Rise when going up and -Fall when going down.

        Terminals: RateLimiter(inp, out).

        Attributes:
            Rise (param): maximum rising slope, V/s (default 1000).
            Fall (param): maximum falling slope (positive number), V/s (default 1000).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Rise = param(1000.0, 'V/s', 'Maximum rising slope')
            self.Fall = param(1000.0, 'V/s', 'Maximum falling slope')
            self._y = None
            self._t = None

        def _value(self, x, t):
            if self._y is None or self._t is None or t < self._t:
                return x
            dt = t - self._t
            step = x - self._y
            up, down = self.Rise * dt, self.Fall * dt
            return self._y + max(-down, min(up, step))

        def analog(self):
            x = float(self.Vin)
            ddt(x)                # stateful element
            t = float(time)
            if accepting():
                y = self._value(x, t)
                self._y, self._t = y, t
                return
            self.Vout += self._value(x, t)
