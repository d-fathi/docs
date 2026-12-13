ShiftRegister
=============

.. code-block:: python

    from pyams.models import ShiftRegister

    X1 = ShiftRegister(din, clk, outs, rst=None, width=None)

.. code-block:: text

    Serial-in shift register.  On the rising edge of Clk (after Tpd) every bit
    moves one place and Din enters at the first one:

        q0 <- Din,  q1 <- q0,  q2 <- q1, ...        Q+ = (Q << 1) | Din

        S = ShiftRegister("din", "clk", ["q0", "q1", "q2", "q3"], rst="rst")

    Terminals: ShiftRegister(din, clk, outs, rst=None, width=None)
        outs  list of the output nodes (first one = the bit that Din enters),
              or a name + width
        rst   asynchronous clear, active high (optional)
    Parameter Ic: initial content (integer, bit i = outs[i]).
    The content can be recorded with setOutPuts("S1.Q").

Parameters
----------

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
