ADC
===

.. code-block:: python

    from pyams.models import ADC

    X1 = ADC(ain, clk, outs, width=None)

.. code-block:: text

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

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vref``
     - ``5.0``
     - V
     - Full-scale reference
