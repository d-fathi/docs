Delay
=====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Delay

    X1 = Delay("inp", "out")
    X1.setParams("Td=1ms")

Terminals
---------

``Delay(inp, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Td``
     - 0.001
     - s
     - Delay
   * - ``Ic``
     - 0.0
     - V
     - Output before the first delayed sample

The symbol of the application sets ``Td=1ms``.

Symbol
------

.. figure:: /_static/images/symbols/Delay_symbol.svg
   :alt: Delay symbol
   :align: center
   :width: 264px

   Delay symbol as displayed in the PyAMS application.

Description
-----------

This class implements a pure time delay:

.. math::

   V_{out}(t) = V_{in}(t - T_d)

The accepted points of the input are stored and the output is read from them by linear interpolation. Before the first delayed sample, that is for :math:`t < T_d`, the output is ``Ic``. If ``Td`` is shorter than the simulation step, the output is interpolated towards the present input. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``Td`` (param): Delay in s, default 1 ms.
* ``Ic`` (param): Output before the first delayed sample in V, default 0.

**Methods**

* ``analog()``: At each accepted time point it stores the time and the input value, and drops the points older than the delay. Otherwise it interpolates the stored points at the time :math:`t - T_d`.

The block keeps a state, so it is used in transient analysis. A new run starts when the time goes back.

Source Code
-----------

.. code-block:: python

    from bisect import bisect_right
    from pyams.lib import signal, param, model
    from pyams.lib import voltage
    from pyams.lib import ddt, accepting, time
    from pyams.models.Comparator import Comparator


    class Delay(model):
        """
        Pure time delay, in volts:  Vout(t) = Vin(t - Td)

        The accepted points of the input are stored and the output is read from
        them by linear interpolation; for t < Td the output is Ic.  If Td is
        shorter than the simulation step the output is interpolated towards the
        present input.

        Terminals: Delay(inp, out).

        Attributes:
            Td (param): delay, s (default 1 ms).
            Ic (param): output before the first delayed sample, V (default 0).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Td = param(1e-3, 's', 'Delay')
            self.Ic = param(0.0, 'V', 'Output before the first delayed sample')
            self._t = []          # accepted times
            self._v = []          # accepted input values

        def analog(self):
            vin = float(self.Vin)
            ddt(vin)              # makes the block a stateful element (see Diac)
            t = float(time)
            if accepting():
                if self._t and t < self._t[-1]:       # a new run starts
                    self._t, self._v = [], []
                if not self._t or t > self._t[-1]:
                    self._t.append(t)
                    self._v.append(vin)
                    lim = t - float(self.Td)
                    while len(self._t) > 2 and self._t[1] < lim:
                        del self._t[0]
                        del self._v[0]
                return
            ts = t - float(self.Td)
            if not self._t or ts < self._t[0]:
                self.Vout += self.Ic
                return
            if ts >= self._t[-1]:
                t0, v0 = self._t[-1], self._v[-1]
                if t > t0:
                    self.Vout += v0 + (vin - v0) * (ts - t0) / (t - t0)
                else:
                    self.Vout += v0
                return
            k = bisect_right(self._t, ts)
            t0, t1 = self._t[k - 1], self._t[k]
            v0, v1 = self._v[k - 1], self._v[k]
            self.Vout += v0 + (v1 - v0) * (ts - t0) / (t1 - t0)
