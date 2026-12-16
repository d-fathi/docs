DAC
===

.. code-block:: python

    from pyams.models import DAC

    U1 = DAC("ins", "out")

Terminals
---------

``DAC(ins, out, width=None)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vref``
     - 5.0
     - V
     - Full-scale reference

Symbol
------

.. figure:: /_static/images/symbols/DAC_symbol.svg
   :alt: DAC symbol
   :align: center
   :width: 328px

   DAC symbol as displayed in the PyAMS application.

Description
-----------

This class implements an N-bit digital-to-analog converter. The digital input bus is converted into a voltage proportional to its value.

The code is the value of the bus, :math:`\sum_i b_i\,2^i` (bit 0 is the least significant), and the ideal output is:

.. math::

   V_{out} = V_{ref}\,\frac{code}{2^N}

The full-scale value is therefore :math:`V_{ref}\,(1 - 2^{-N})`.

**Attributes**

* ``B`` (dsignal bus): Digital input, least significant bit first. The number of bits is the width of the bus.
* ``Vout`` (signal): Analog output voltage, measured against ground.
* ``Iout`` (signal): Output current from the output node to ground.
* ``Vref`` (param): Reference voltage, default 5 V.
* ``Tpd`` (param): Delay between a change of the code and the change of the output, default 10 ns.
* ``Rout`` and ``Cout`` (param): Output resistance (100 Ω) and capacitance (10 pF). The output follows the code with the time constant :math:`R_{out} C_{out}`.

**Methods**

* ``digital()``: When an input bit changes, it computes the new code and applies it after ``Tpd`` (state ``code``).
* ``analog()``: Drives the output node through ``Rout`` and ``Cout``:

  .. math::

     I_{out} = \frac{V - V_{target}}{R_{out}} + C_{out}\,\frac{dV}{dt}, \qquad V_{target} = V_{ref}\,\frac{code}{2^N}

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, signal, dsignal, voltage, current, ddt
    from ._digital import pins


    class DAC(model):
        """
        N-bit digital-to-analog converter:

            Vout = Vref * code / 2**N,      code = sum(bit_i * 2**i)

        The input is a bus B (bit 0 = LSB); the output is an analog node.

            D = DAC(["b0", "b1", "b2", "b3"], "aout")       # 4 bits, b0 = LSB
            D = DAC("b", "aout", width=8)                   # nodes b[0] .. b[7]

        Terminals: DAC(ins, out, width=None)
        Parameters:
            Vref  full-scale reference (V)                       5
            Tpd   conversion delay (s)                           10 ns
            Rout, Cout  analog output stage                      100 ohm, 10 pF
            Vol, Voh, Vil, Vih  logic levels of the input bits
        The output follows the code after Tpd and settles with Rout * Cout.
        """
        digital_state = ('code',)

        def __init__(self, ins, out, width=None):
            self.B = pins(self, 'B', ins, width, 'in')
            self.Vout = signal('in', voltage, out, '0')
            self.Iout = signal('out', current, out, '0')
            self.Vref = param(5.0, 'V', 'Full-scale reference')
            self.code = 0

        def digital_reset(self):
            self.code = 0

        def digital(self):
            self.after(float(self.Tpd), 'code', int(self.B))

        def analog(self):
            v = float(self.Vout)
            target = float(self.Vref) * self.code / (1 << len(self.B))
            self.Iout += (v - target) / float(self.Rout) + float(self.Cout) * ddt(v)
