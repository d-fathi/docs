Counter
=======

.. code-block:: python

    from pyams.models import Counter

    X1 = Counter(clk, outs, rst=None, en=None, width=None)

.. code-block:: text

    Synchronous binary counter: the count changes on the rising edge of Clk
    (after Tpd).  The output is a bus Q (bit 0 = LSB).

        C = Counter("clk", ["q0", "q1", "q2"], rst="rst")      # 3 bits, q0 = LSB
        C = Counter("clk", "q", width=4)                       # nodes q[0] .. q[3]

    Terminals: Counter(clk, outs, rst=None, en=None, width=None)
        outs  list of the output nodes (LSB first), or a name + width
        rst   asynchronous clear, active high (optional)
        en    count enable, active high (optional, counts when left out)
    Parameters:
        Mod   modulus (count 0 .. Mod-1, then 0 again); 0 = 2**bits   (0)
        Down  1 = count down                                         (0)
        Ic    initial count                                          (0)
    The count can be recorded with setOutPuts("C1.Q").

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Mod``
     - ``0.0``
     - –
     - Modulus (0 = 2**bits)
   * - ``Down``
     - ``0.0``
     - –
     - 1 = count down
   * - ``Ic``
     - ``0.0``
     - –
     - Initial count
