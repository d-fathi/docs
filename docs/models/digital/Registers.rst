Registers
=========

Register
--------

.. code-block:: python

    from pyams.models import Register

    X1 = Register(d, clk, q, en=None, rst=None, width=None)

.. code-block:: text

    N-bit parallel register (positive edge): on the rising edge of Clk, Q takes D (when En = 1, if
    the optional enable pin is used).  Optional asynchronous clear Rst (active high).

        R = Register(["d0", "d1", "d2", "d3"], "clk", ["q0", "q1", "q2", "q3"], en="load", rst="rst")

    Terminals: Register(d, clk, q, en=None, rst=None, width=None)
    Parameter Ic: initial content (integer).

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ic``
     - ``0.0``
     - –
     - Initial content (integer)

TFF
---

.. code-block:: python

    from pyams.models import TFF

    X1 = TFF(t, clk, q, qn=None, rst=None)

.. code-block:: text

    Toggle flip-flop (positive edge): on the rising edge of Clk, Q toggles when T = 1 and holds when
    T = 0   (Q+ = Q ^ T).  With T = 1 it divides the clock frequency by 2.

    Terminals: TFF(t, clk, q, qn=None, rst=None)       Parameter Ic: initial Q.

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ic``
     - ``0.0``
     - –
     - Initial Q

LFSR
----

.. code-block:: python

    from pyams.models import LFSR

    X1 = LFSR(clk, outs, rst=None, width=None)

.. code-block:: text

    Linear-feedback shift register (Fibonacci type), a pseudo-random sequence generator.  On the
    rising edge of Clk the register shifts left and the new bit 0 is the XOR of the tapped bits:

        Q+ = ((Q << 1) | parity(Q & Taps)) & (2**N - 1)

    With the default taps the sequence has the maximum period 2**N - 1 (N = 2 ... 16); the all-zero
    state is never reached, so the seed Ic must not be 0.

    Terminals: LFSR(clk, outs, rst=None, width=None)
        outs  output nodes (list, LSB first) or a name + width;  rst  asynchronous load of the seed (optional)
    Parameters:
        Ic    seed (integer, not 0)                              1
        Taps  feedback tap mask (bit i = Q[i]); 0 = default maximum-length taps   0

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ic``
     - ``1.0``
     - –
     - Seed (not 0)
   * - ``Taps``
     - ``0.0``
     - –
     - Tap mask (0 = maximum-length default)
