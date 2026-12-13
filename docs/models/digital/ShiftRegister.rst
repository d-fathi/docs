Shift Register
==============

.. code-block:: python

    from pyams.models import ShiftRegister

    U1 = ShiftRegister("din", "clk", "outs")

Terminals
---------

``ShiftRegister(din, clk, outs, rst=None, width=None)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ic``
     - 0.0
     - –
     - Initial content (integer)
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

.. figure:: /_static/images/symbols/ShiftRegister_symbol.svg
   :alt: Shift Register symbol
   :align: center
   :width: 336px

   Shift Register symbol as displayed in the PyAMS application.

Description
-----------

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

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class ShiftRegister(model):
        """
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
        """
        def __init__(self, din, clk, outs, rst=None, width=None):
            self.Din = dsignal('in', din)
            self.Clk = dsignal('in', clk)
            self._has_rst = rst is not None
            if self._has_rst:
                self.Rst = dsignal('in', rst)
            self.Q = pins(self, 'Q', outs, width, 'out')
            self.Ic = param(0.0, ' ', 'Initial content (integer)')

        def digital_reset(self):
            self.Q.reset(int(float(self.Ic)))

        def digital(self):
            edge = self.Clk.rising
            if self._has_rst and self.Rst:
                self.Q <<= 0
                return
            if edge:
                self.Q <<= (self.Q << 1) | self.Din
