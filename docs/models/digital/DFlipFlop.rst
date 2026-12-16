D Flip-Flop
===========

.. code-block:: python

    from pyams.models import DFF

    U1 = DFF("d", "clk", "q")

Terminals
---------

``DFF(d, clk, q, qn=None, rst=None, set_=None)``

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

.. figure:: /_static/images/symbols/DFlipFlop_symbol.svg
   :alt: D Flip-Flop symbol
   :align: center
   :width: 306px

   D Flip-Flop symbol as displayed in the PyAMS application.

Description
-----------

This class implements a positive-edge-triggered D flip-flop. Q takes the value of D at each rising edge of the clock, and keeps it until the next edge.

.. math::

   Q^{+} = D \quad \text{(on the rising edge of Clk)}

The optional asynchronous inputs act at any time, without the clock. The reset has priority over the set.

.. list-table::
   :header-rows: 1

   * - Rst
     - Set
     - Clk
     - Q
   * - 1
     - X
     - X
     - 0
   * - 0
     - 1
     - X
     - 1
   * - 0
     - 0
     - rising edge
     - D
   * - 0
     - 0
     - other
     - holds

**Attributes**

* ``D`` (dsignal): Data input.
* ``Clk`` (dsignal): Clock; the flip-flop reacts to its rising edge.
* ``Q`` and ``Qn`` (dsignal): The output and its complement (``Qn`` is optional).
* ``Rst`` and ``Set`` (dsignal): Optional asynchronous reset and set, active high.
* ``Ic`` (param): Initial value of Q, default 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital_reset()``: Sets the initial state from ``Ic``.
* ``digital()``: On the rising edge of ``Clk`` it assigns ``D`` to ``Q`` after ``Tpd``; the asynchronous inputs are checked first.

With ``Qn`` connected back to ``D`` the flip-flop divides the clock frequency by two.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal


    class _FF(model):
        def _pins(self, q, qn, rst, set_):
            self.Q = dsignal('out', q)
            self._has_qn = qn is not None
            if self._has_qn:
                self.Qn = dsignal('out', qn, init=1)
            self._has_rst = rst is not None
            if self._has_rst:
                self.Rst = dsignal('in', rst)
            self._has_set = set_ is not None
            if self._has_set:
                self.Set = dsignal('in', set_)
            self.Ic = param(0.0, ' ', 'Initial Q')

        def digital_reset(self):
            ic = 1 if float(self.Ic) > 0.5 else 0
            self.Q.reset(ic)
            if self._has_qn:
                self.Qn.reset(1 - ic)

        def _load(self, v):
            self.Q <<= v
            if self._has_qn:
                self.Qn <<= ~v

        def _async(self):
            """Asynchronous reset / set (active high, reset first); True if active."""
            if self._has_rst and self.Rst:
                self._load(0)
                return True
            if self._has_set and self.Set:
                self._load(1)
                return True
            return False


    class DFF(_FF):
        """
        Positive-edge D flip-flop: Q takes D on the rising edge of Clk (after Tpd).
        Optional asynchronous reset (rst) and set (set_) pins, active high, reset first.

        Terminals: DFF(d, clk, q, qn=None, rst=None, set_=None)
        Parameter Ic: initial Q (0 or 1).
        """
        def __init__(self, d, clk, q, qn=None, rst=None, set_=None):
            self.D = dsignal('in', d)
            self.Clk = dsignal('in', clk)
            self._pins(q, qn, rst, set_)

        def digital(self):
            edge = self.Clk.rising
            if self._async():
                return
            if edge:
                self._load(self.D)
