Arithmetic
==========

.. code-block:: python

    from pyams.models import Adder

    X1 = Adder(a, b, s, cin=None, cout=None, width=None)

.. code-block:: text

    N-bit binary adder with carry:   {Cout, S} = A + B + Cin

        AD = Adder(["a0", "a1", "a2", "a3"], ["b0", "b1", "b2", "b3"], ["s0", "s1", "s2", "s3"], cin="ci", cout="co")
        AD = Adder("a", "b", "s", cout="co", width=8)           # 8 bits, nodes a[0..7] ...

    Terminals: Adder(a, b, s, cin=None, cout=None, width=None)
        a, b, s  buses (lists of nodes, LSB first, or names + width), cin / cout single bits (optional)
    A half adder is Adder with width 1 and no carry in, a full adder width 1 with carry in.
