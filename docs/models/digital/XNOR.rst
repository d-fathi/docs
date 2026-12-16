XNOR
====

.. code-block:: python

    from pyams.models import XNOR

    U1 = XNOR("a", "b", "y")

Terminals
---------

``XNOR(a, b, y)``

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

.. figure:: /_static/images/symbols/XNOR_symbol.svg
   :alt: XNOR symbol
   :align: center
   :width: 207px

   XNOR symbol as displayed in the PyAMS application.

Description
-----------

This class implements a 2-input XNOR (exclusive NOR) gate.

The output is 1 when the two inputs are equal.

Truth table:

.. list-table::
   :header-rows: 1

   * - A
     - B
     - Y
   * - 0
     - 0
     - 1
   * - 0
     - 1
     - 0
   * - 1
     - 0
     - 0
   * - 1
     - 1
     - 1

.. math::

   Y = \overline{A \oplus B}

**Attributes**

* ``A`` and ``B`` (dsignal): The two inputs.
* ``Y`` (dsignal): The output.
* ``Tpd`` (param): Propagation delay, default 10 ns. A pulse shorter than ``Tpd`` at the input does not appear at the output.
* ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Computes the logic function of the inputs and assigns it to ``Y`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, dsignal


    class _Gate(model):
        """Gate with the inputs A, B and the output Y (one bit each).  The output
        follows the inputs after the propagation delay Tpd (inertial: pulses
        shorter than Tpd are filtered out)."""
        def _setup(self, ins, out):
            self.A = dsignal('in', ins[0])
            if len(ins) > 1:
                self.B = dsignal('in', ins[1])
            self.Y = dsignal('out', out)

        def digital(self):
            if hasattr(self, 'B'):
                self.Y <<= self.logic(self.A, self.B) & 1
            else:
                self.Y <<= self.logic(self.A) & 1


    class XNOR(_Gate):
        """2-input XNOR.  XNOR(a, b, y)."""
        def __init__(self, a, b, y):
            self._setup((a, b), y)

        def logic(self, a, b):
            return ~(a ^ b)
