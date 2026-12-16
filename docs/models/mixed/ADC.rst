ADC
===

.. code-block:: python

    from pyams.models import ADC

    U1 = ADC("ain", "clk", "outs")

Terminals
---------

``ADC(ain, clk, outs, width=None)``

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
   * - ``Voh``
     - 5.0
     - V
     - Output high level
   * - ``Vol``
     - 0.0
     - V
     - Output low level
   * - ``Vil``
     - 0.3
     - –
     - Input low threshold (fraction of Voh - Vol)
   * - ``Vih``
     - 0.7
     - –
     - Input high threshold (fraction of Voh - Vol)
   * - ``Rout``
     - 100.0
     - Ω
     - Output resistance
   * - ``Cout``
     - 1e-11
     - F
     - Output capacitance
   * - ``Tpd``
     - 1e-08
     - s
     - Propagation delay

The last seven parameters are the logic family, shared by all digital models (see :doc:`/modeling`).

Symbol
------

.. figure:: /_static/images/symbols/ADC_symbol.svg
   :alt: ADC symbol
   :align: center
   :width: 306px

   ADC symbol as displayed in the PyAMS application.

Description
-----------

This class implements an N-bit analog-to-digital converter with a clock. The analog input is sampled on the rising edge of the clock and the result is put on a digital bus.

The number of bits is the width of the output bus. The code is the input voltage in units of the least significant bit, limited to the range of the converter:

.. math::

   code = \left\lfloor \frac{V_{in}}{V_{ref}}\, 2^N \right\rfloor, \qquad 0 \le code \le 2^N - 1

**Attributes**

* ``Ain`` (signal): Analog input voltage. It draws no current.
* ``Clk`` (dsignal): Clock. The conversion is done on its rising edge.
* ``D`` (dsignal bus): Output code, least significant bit first (``D[0]`` is the LSB). With ``width=8`` the nodes are ``d[0]`` to ``d[7]``.
* ``Vref`` (param): Full-scale reference voltage, default 5 V.
* ``Tpd`` (param): Delay between the clock edge and the new code, default 10 ns.

**Methods**

* ``digital()``: On each rising edge of ``Clk`` it reads the input, computes the code and puts it on ``D`` after ``Tpd``.

**Notes**

Use ``setOutPuts("A1.D")`` to record the code as a number in the results. The levels and the delay of the output bits are those of the logic family (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from math import floor
    from pyams.lib import model, param, signal, dsignal, voltage
    from ._digital import pins


    class ADC(model):
        """
        N-bit analog-to-digital converter, sampling on the rising edge of Clk:

            code = floor(Vin / Vref * 2**N), limited to 0 .. 2**N - 1

        The result appears on the output bus D (LSB first) after the conversion
        time Tpd.  The analog input draws no current.

            A = ADC("ain", "clk", ["d0", "d1", "d2", "d3"])      # 4 bits
            A = ADC("ain", "clk", "d", width=8)                  # nodes d[0] .. d[7]

        Terminals: ADC(ain, clk, outs, width=None)
        Parameters:
            Vref  full-scale reference (V)         5
            Tpd   conversion time (s)              10 ns
        and the logic family of dsignal (Voh, Vol, Rout, Cout, Vil, Vih).
        The code can be recorded with setOutPuts("A1.D").
        """
        def __init__(self, ain, clk, outs, width=None):
            self.Ain = signal('in', voltage, ain, '0')
            self.Clk = dsignal('in', clk)
            self.D = pins(self, 'D', outs, width, 'out')
            self.Vref = param(5.0, 'V', 'Full-scale reference')

        def digital(self):
            if self.Clk.rising:
                full = 1 << len(self.D)
                code = int(floor(float(self.Ain) / float(self.Vref) * full))
                self.D <<= max(0, min(full - 1, code))
