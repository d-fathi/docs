T Flip-Flop
===========

.. code-block:: python

    from pyams.models import TFF

    U1 = TFF("t", "clk", "q")

Terminals
---------

``TFF(t, clk, q, qn=None, rst=None)``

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
     - Initial Q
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

.. figure:: /_static/images/symbols/TFlipFlop_symbol.svg
   :alt: T Flip-Flop symbol
   :align: center
   :width: 337px

   T Flip-Flop symbol as displayed in the PyAMS application.

Description
-----------

.. code-block:: text

    Toggle flip-flop (positive edge): on the rising edge of Clk, Q toggles when T = 1 and holds when
    T = 0   (Q+ = Q ^ T).  With T = 1 it divides the clock frequency by 2.

    Terminals: TFF(t, clk, q, qn=None, rst=None)       Parameter Ic: initial Q.

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class TFF(model):
        """
        Toggle flip-flop (positive edge): on the rising edge of Clk, Q toggles when T = 1 and holds when
        T = 0   (Q+ = Q ^ T).  With T = 1 it divides the clock frequency by 2.

        Terminals: TFF(t, clk, q, qn=None, rst=None)       Parameter Ic: initial Q.
        """
        def __init__(self, t, clk, q, qn=None, rst=None):
            self.T = dsignal('in', t)
            self.Clk = dsignal('in', clk)
            self.Q = dsignal('out', q)
            self._qn = qn is not None
            if self._qn:
                self.Qn = dsignal('out', qn, init=1)
            self._rst = rst is not None
            if self._rst:
                self.Rst = dsignal('in', rst)
            self.Ic = param(0.0, ' ', 'Initial Q')

        def digital_reset(self):
            ic = 1 if float(self.Ic) > 0.5 else 0
            self.Q.reset(ic)
            if self._qn:
                self.Qn.reset(1 - ic)

        def _load(self, v):
            self.Q <<= v
            if self._qn:
                self.Qn <<= 1 - v

        def digital(self):
            edge = self.Clk.rising
            if self._rst and self.Rst:
                self._load(0)
            elif edge and self.T:
                self._load(1 - int(self.Q))
