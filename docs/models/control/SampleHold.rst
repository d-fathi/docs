SampleHold
==========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import SampleHold

    X1 = SampleHold("inp", "clk", "out")

Terminals
---------

``SampleHold(inp, clk, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vth``
     - 2.5
     - V
     - Clock threshold
   * - ``Ic``
     - 0.0
     - V
     - Output before the first sample

Symbol
------

.. figure:: /_static/images/symbols/SampleHold_symbol.svg
   :alt: SampleHold symbol
   :align: center
   :width: 219px

   SampleHold symbol as displayed in the PyAMS application.

Description
-----------

This class implements a sample and hold. On each rising edge of the clock input, when ``clk`` crosses ``Vth`` upwards, the input is sampled. The output keeps this value until the next edge.

The sample is taken at the first accepted point after the edge, so it is as accurate as the simulation step. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage, the signal to sample.
* ``Vclk`` (signal): Clock voltage.
* ``Vout`` (signal): Output voltage.
* ``Vth`` (param): Clock threshold in V, default 2.5.
* ``Ic`` (param): Output before the first sample in V, default 0.

**Methods**

* ``analog()``: At each accepted point it compares the clock with its previous value; on a rising crossing of ``Vth`` it stores the input. The output is the stored value, or ``Ic`` before the first sample.

Use a clock with a finite rise time and a small step (analysis option ``max_step``). The block is used in transient analysis.

Source Code
-----------

.. code-block:: python

    from bisect import bisect_right
    from pyams.lib import signal, param, model
    from pyams.lib import voltage
    from pyams.lib import ddt, accepting, time
    from pyams.models.Comparator import Comparator


    class SampleHold(model):
        """
        Sample and hold, in volts: on each rising edge of the clock input (clk
        crossing Vth upwards) the input is sampled, and the output keeps that
        value until the next edge.  The sample is taken at the first accepted
        point after the edge, so it is as accurate as the simulation step.

        Terminals: SampleHold(inp, clk, out).

        Attributes:
            Vth (param): clock threshold, V (default 2.5).
            Ic  (param): output before the first sample, V (default 0).
        """
        def __init__(self, inp, clk, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vclk = signal('in', voltage, clk, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Vth = param(2.5, 'V', 'Clock threshold')
            self.Ic = param(0.0, 'V', 'Output before the first sample')
            self._held = None
            self._clk = None
            self._tlast = 0.0

        def analog(self):
            x = float(self.Vin)
            c = float(self.Vclk)
            ddt(x)                # stateful element
            if accepting():
                t = float(time)
                if t < self._tlast:                  # a new run starts
                    self._held, self._clk = None, None
                self._tlast = t
                if self._clk is not None and self._clk < self.Vth <= c:
                    self._held = x
                self._clk = c
                return
            self.Vout += self.Ic if self._held is None else self._held
