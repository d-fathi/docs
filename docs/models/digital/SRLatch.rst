SR Latch
========

.. code-block:: python

    from pyams.models import SRLatch

    U1 = SRLatch("s", "r", "q", "qn")

Terminals
---------

``SRLatch(s, r, q, qn)``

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

.. figure:: /_static/images/symbols/SRLatch_symbol.svg
   :alt: SR Latch symbol
   :align: center
   :width: 336px

   SR Latch symbol as displayed in the PyAMS application.

Description
-----------

This class implements an SR latch of the NOR type, with active-high inputs. It stores one bit.

.. list-table::
   :header-rows: 1

   * - S
     - R
     - Q
     - Qn
   * - 0
     - 0
     - holds
     - holds
   * - 1
     - 0
     - 1
     - 0
   * - 0
     - 1
     - 0
     - 1
   * - 1
     - 1
     - 0
     - 0 (forbidden state)

When S and R are 1 together both outputs go to 0. This is the forbidden state of the NOR latch, and the latch state after it returns to 0, 0 is not defined by the inputs.

**Attributes**

* ``S`` and ``R`` (dsignal): Set and reset inputs, active high.
* ``Q`` and ``Qn`` (dsignal): The output and its complement.
* ``Ic`` (param): Initial value of Q at the start of the simulation, 0 or 1, default 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital_reset()``: Sets the initial state from ``Ic``.
* ``digital()``: Applies the table above to ``Q`` and ``Qn`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal


    class SRLatch(model):
        """
        SR latch (NOR type, active-high inputs).
            S = 1, R = 0 -> Q = 1      S = 0, R = 1 -> Q = 0
            S = 0, R = 0 -> holds      S = 1, R = 1 -> Q = Qn = 0 (forbidden state)

        Terminals: SRLatch(s, r, q, qn)       Parameter Ic: initial Q (0 or 1).
        """
        def __init__(self, s, r, q, qn):
            self.S = dsignal('in', s)
            self.R = dsignal('in', r)
            self.Q = dsignal('out', q)
            self.Qn = dsignal('out', qn, init=1)
            self.Ic = param(0.0, ' ', 'Initial Q')

        def digital_reset(self):
            ic = 1 if float(self.Ic) > 0.5 else 0
            self.Q.reset(ic)
            self.Qn.reset(1 - ic)

        def digital(self):
            s, r = int(self.S), int(self.R)
            if s and not r:
                self.Q <<= 1; self.Qn <<= 0
            elif r and not s:
                self.Q <<= 0; self.Qn <<= 1
            elif s and r:
                self.Q <<= 0; self.Qn <<= 0
