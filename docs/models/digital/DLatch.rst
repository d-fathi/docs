D Latch
=======

.. code-block:: python

    from pyams.models import DLatch

    U1 = DLatch("d", "en", "q", "qn")

Terminals
---------

``DLatch(d, en, q, qn)``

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

.. figure:: /_static/images/symbols/DLatch_symbol.svg
   :alt: D Latch symbol
   :align: center
   :width: 336px

   D Latch symbol as displayed in the PyAMS application.

Description
-----------

This class implements a D latch, a level-sensitive memory: while the enable input is high it is transparent, and when the enable falls it keeps the last value of D.

.. list-table::
   :header-rows: 1

   * - En
     - D
     - Q
     - Qn
   * - 0
     - X
     - holds
     - holds
   * - 1
     - 0
     - 0
     - 1
   * - 1
     - 1
     - 1
     - 0

**Attributes**

* ``D`` (dsignal): Data input.
* ``En`` (dsignal): Enable, active high.
* ``Q`` and ``Qn`` (dsignal): The output and its complement.
* ``Ic`` (param): Initial value of Q, default 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital_reset()``: Sets the initial state from ``Ic``.
* ``digital()``: While ``En`` is high, ``Q`` takes the value of ``D`` and ``Qn`` its complement, after ``Tpd``.

Compared with the D flip-flop (:doc:`DFlipFlop`), the latch follows D during the whole time the enable is high, while the flip-flop samples D only on the clock edge.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal


    class DLatch(model):
        """
        D latch: transparent (Q follows D) while En = 1, holds while En = 0.

        Terminals: DLatch(d, en, q, qn)       Parameter Ic: initial Q.
        """
        def __init__(self, d, en, q, qn):
            self.D = dsignal('in', d)
            self.En = dsignal('in', en)
            self.Q = dsignal('out', q)
            self.Qn = dsignal('out', qn, init=1)
            self.Ic = param(0.0, ' ', 'Initial Q')

        def digital_reset(self):
            ic = 1 if float(self.Ic) > 0.5 else 0
            self.Q.reset(ic)
            self.Qn.reset(1 - ic)

        def digital(self):
            if self.En:
                self.Q <<= self.D
                self.Qn <<= ~self.D
