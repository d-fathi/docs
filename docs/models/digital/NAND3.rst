NAND3
=====

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import NAND3

    U1 = NAND3("a", "b", "c", "y")

Terminals
---------

``NAND3(a, b, c, y)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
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

.. figure:: /_static/images/symbols/NAND3_symbol.svg
   :alt: NAND3 symbol
   :align: center
   :width: 204px

   NAND3 symbol as displayed in the PyAMS application.

Description
-----------

This class implements a 3-input NAND gate.

The output is 0 only when the three inputs are 1.

Truth table:

.. list-table::
   :header-rows: 1

   * - A
     - B
     - C
     - Y
   * - 0
     - 0
     - 0
     - 1
   * - 0
     - 0
     - 1
     - 1
   * - 0
     - 1
     - 0
     - 1
   * - 0
     - 1
     - 1
     - 1
   * - 1
     - 0
     - 0
     - 1
   * - 1
     - 0
     - 1
     - 1
   * - 1
     - 1
     - 0
     - 1
   * - 1
     - 1
     - 1
     - 0

.. math::

   Y = \overline{A \cdot B \cdot C}

**Attributes**

* ``A``, ``B`` and ``C`` (dsignal): The three inputs.
* ``Y`` (dsignal): The output.
* ``Tpd`` (param): Propagation delay, default 10 ns. A pulse shorter than ``Tpd`` at the input does not appear at the output.
* ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Computes the logic function of the three inputs and assigns it to ``Y`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

This model is part of the PyAMS software 0.9.0; it is not in the PyPI library yet.

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, dsignal


    class _Gate3(model):
        """Gate with the inputs A, B, C and the output Y (one bit each).  The output
        follows the inputs after the propagation delay Tpd (see dsignal: logic family
        and delay are the same as in Gates.py)."""
        def _setup(self, a, b, c, y):
            self.A = dsignal('in', a)
            self.B = dsignal('in', b)
            self.C = dsignal('in', c)
            self.Y = dsignal('out', y)

        def digital(self):
            self.Y <<= self.logic(self.A, self.B, self.C) & 1


    class NAND3(_Gate3):
        """3-input NAND.  NAND3(a, b, c, y)."""
        def __init__(self, a, b, c, y):
            self._setup(a, b, c, y)

        def logic(self, a, b, c):
            return ~(a & b & c)
