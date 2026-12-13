DAC
===

.. code-block:: python

    from pyams.models import DAC

    X1 = DAC(ins, out, width=None)

.. code-block:: text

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
