Magnitude Comparator
====================

.. code-block:: python

    from pyams.models import MagnitudeComparator

    U1 = MagnitudeComparator("a", "b")

Terminals
---------

``MagnitudeComparator(a, b, gt=None, eq=None, lt=None, width=None)``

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

.. figure:: /_static/images/symbols/MagnitudeComparator_symbol.svg
   :alt: Magnitude Comparator symbol
   :align: center
   :width: 336px

   Magnitude Comparator symbol as displayed in the PyAMS application.

Description
-----------

This class implements a magnitude comparator of two N-bit numbers A and B. It has three outputs, and any of them can be left out:

.. list-table::
   :header-rows: 1

   * - Output
     - Is 1 when
   * - ``Gt``
     - A > B
   * - ``Eq``
     - A = B
   * - ``Lt``
     - A < B

The buses are read as unsigned numbers, least significant bit first.

**Attributes**

* ``A`` and ``B`` (dsignal bus): The two numbers. They must have the same width.
* ``Gt``, ``Eq`` and ``Lt`` (dsignal): Optional outputs.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Compares ``A`` and ``B`` and sets the three outputs.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class MagnitudeComparator(model):
        """
        Magnitude comparator of two buses A and B:  Gt = (A > B),  Eq = (A == B),  Lt = (A < B).
        Any of the three outputs may be left out (None).

        Terminals: MagnitudeComparator(a, b, gt=None, eq=None, lt=None, width=None)
            a, b  bus nodes (lists of the same length) or names + width
        """
        def __init__(self, a, b, gt=None, eq=None, lt=None, width=None):
            self.A = pins(self, 'A', a, width, 'in')
            self.B = pins(self, 'B', b, width, 'in')
            if len(self.A) != len(self.B):
                raise ValueError('MagnitudeComparator: A and B must have the same width')
            self._o = []
            for nm, node in (('Gt', gt), ('Eq', eq), ('Lt', lt)):
                if node is not None:
                    setattr(self, nm, dsignal('out', node))
                    self._o.append(nm)

        def digital(self):
            a, b = int(self.A), int(self.B)
            for nm, res in (('Gt', a > b), ('Eq', a == b), ('Lt', a < b)):
                if nm in self._o:
                    getattr(self, nm).set(res)
