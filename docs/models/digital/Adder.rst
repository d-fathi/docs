Adder
=====

.. code-block:: python

    from pyams.models import Adder

    U1 = Adder("a", "b", "s")

Terminals
---------

``Adder(a, b, s, cin=None, cout=None, width=None)``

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

.. figure:: /_static/images/symbols/Adder_symbol.svg
   :alt: Adder symbol
   :align: center
   :width: 336px

   Adder symbol as displayed in the PyAMS application.

Description
-----------

This class implements a binary adder of N bits (the width of the buses). With one bit it is a half adder (no carry in) or a full adder (with carry in).

.. math::

   \{C_{out}, S\} = A + B + C_{in}

The sum ``S`` has N bits and the carry out ``Cout`` is the bit above it:

.. math::

   S = (A + B + C_{in}) \bmod 2^N, \qquad C_{out} = \left\lfloor \frac{A + B + C_{in}}{2^N} \right\rfloor

**Attributes**

* ``A`` and ``B`` (dsignal bus): The two operands, least significant bit first.
* ``S`` (dsignal bus): The sum, with the same width.
* ``Cin`` (dsignal): Optional carry input.
* ``Cout`` (dsignal): Optional carry output.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout`` (param): The logic family (the output capacitance of the family is not repeated here to avoid confusion with the carry output).

**Methods**

* ``digital()``: Computes the total and assigns it to ``S`` (and ``Cout``) after ``Tpd``. The model is combinational: it reacts to any change of its inputs.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, dsignal
    from ._digital import pins


    class Adder(model):
        """
        N-bit binary adder with carry:   {Cout, S} = A + B + Cin

            AD = Adder(["a0", "a1", "a2", "a3"], ["b0", "b1", "b2", "b3"], ["s0", "s1", "s2", "s3"], cin="ci", cout="co")
            AD = Adder("a", "b", "s", cout="co", width=8)           # 8 bits, nodes a[0..7] ...

        Terminals: Adder(a, b, s, cin=None, cout=None, width=None)
            a, b, s  buses (lists of nodes, LSB first, or names + width), cin / cout single bits (optional)
        A half adder is Adder with width 1 and no carry in, a full adder width 1 with carry in.
        """
        def __init__(self, a, b, s, cin=None, cout=None, width=None):
            self.A = pins(self, 'A', a, width, 'in')
            self.B = pins(self, 'B', b, width, 'in')
            self.S = pins(self, 'S', s, width, 'out')
            if not len(self.A) == len(self.B) == len(self.S):
                raise ValueError('Adder: A, B and S must have the same width')
            self._cin = cin is not None
            if self._cin:
                self.Cin = dsignal('in', cin)
            self._cout = cout is not None
            if self._cout:
                self.Cout = dsignal('out', cout)

        def digital(self):
            total = self.A + self.B + (self.Cin if self._cin else 0)
            self.S <<= total
            if self._cout:
                self.Cout <<= total >> len(self.S)
