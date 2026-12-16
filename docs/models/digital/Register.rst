Register
========

.. code-block:: python

    from pyams.models import Register

    U1 = Register("d", "clk", "q")

Terminals
---------

``Register(d, clk, q, en=None, rst=None, width=None)``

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

.. figure:: /_static/images/symbols/Register_symbol.svg
   :alt: Register symbol
   :align: center
   :width: 336px

   Register symbol as displayed in the PyAMS application.

Description
-----------

This class implements an N-bit parallel register: on each rising edge of the clock, the output bus takes the value of the input bus and keeps it until the next edge. It is a group of D flip-flops with a common clock.

.. math::

   Q^{+} = D \quad \text{(on the rising edge of Clk, when enabled)}

**Attributes**

* ``D`` (dsignal bus): Data input, least significant bit first.
* ``Clk`` (dsignal): Clock; the register reacts to its rising edge.
* ``Q`` (dsignal bus): The stored value. ``D`` and ``Q`` must have the same width.
* ``En`` (dsignal): Optional load enable. When it is used, the register loads only if it is high at the edge.
* ``Rst`` (dsignal): Optional asynchronous clear, active high.
* ``Ic`` (param): Initial content (an integer), default 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital_reset()``: Loads the initial content ``Ic``.
* ``digital()``: Clears the register when ``Rst`` is high, otherwise assigns ``D`` to ``Q`` on the rising edge of ``Clk`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class Register(model):
        """
        N-bit parallel register (positive edge): on the rising edge of Clk, Q takes D (when En = 1, if
        the optional enable pin is used).  Optional asynchronous clear Rst (active high).

            R = Register(["d0", "d1", "d2", "d3"], "clk", ["q0", "q1", "q2", "q3"], en="load", rst="rst")

        Terminals: Register(d, clk, q, en=None, rst=None, width=None)
        Parameter Ic: initial content (integer).
        """
        def __init__(self, d, clk, q, en=None, rst=None, width=None):
            self.D = pins(self, 'D', d, width, 'in')
            self.Clk = dsignal('in', clk)
            self.Q = pins(self, 'Q', q, width, 'out')
            if len(self.D) != len(self.Q):
                raise ValueError('Register: D and Q must have the same width')
            self._en = en is not None
            if self._en:
                self.En = dsignal('in', en)
            self._rst = rst is not None
            if self._rst:
                self.Rst = dsignal('in', rst)
            self.Ic = param(0.0, ' ', 'Initial content (integer)')

        def digital_reset(self):
            self.Q.reset(int(float(self.Ic)))

        def digital(self):
            edge = self.Clk.rising
            if self._rst and self.Rst:
                self.Q <<= 0
            elif edge and (self.En if self._en else 1):
                self.Q <<= self.D
