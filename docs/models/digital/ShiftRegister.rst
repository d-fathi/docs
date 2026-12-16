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

This class implements a serial-in, parallel-out shift register. On each rising edge of the clock every bit moves one place and the serial input enters at the bottom:

.. math::

   Q^{+} = (Q \ll 1) \,|\, D_{in}

That is ``q0`` takes ``Din``, ``q1`` takes the old ``q0``, ``q2`` the old ``q1``, and so on; the last bit is lost.

**Attributes**

* ``Din`` (dsignal): Serial data input.
* ``Clk`` (dsignal): Clock; the register reacts to its rising edge.
* ``Q`` (dsignal bus): The bits, ``Q[0]`` is the newest.
* ``Rst`` (dsignal): Optional asynchronous clear, active high.
* ``Ic`` (param): Initial content (an integer), default 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital_reset()``: Loads the initial content ``Ic``.
* ``digital()``: Clears the register when ``Rst`` is high, otherwise shifts on the rising edge of ``Clk`` and assigns the result to ``Q`` after ``Tpd``.

It converts a serial stream into a parallel word, and with ``Q`` fed back into ``Din`` it can be used as a ring counter.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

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
