Gray to Binary
==============

.. code-block:: python

    from pyams.models import GrayToBinary

    U1 = GrayToBinary("ins", "outs")

Terminals
---------

``GrayToBinary(ins, outs, width=None)``

Parameters
----------

This model has no parameters.

Symbol
------

.. figure:: /_static/images/symbols/GraytoBinary_symbol.svg
   :alt: Gray to Binary symbol
   :align: center
   :width: 361px

   Gray to Binary symbol as displayed in the PyAMS application.

Description
-----------

This class converts a Gray code back into a binary code. It is the inverse of :doc:`BinarytoGray`.

.. math::

   B = G \oplus (G \gg 1) \oplus (G \gg 2) \oplus \dots

Each output bit is the XOR of the corresponding input bit and all the input bits above it.

**Attributes**

* ``G`` (dsignal bus): The Gray input, least significant bit first.
* ``B`` (dsignal bus): The binary output, with the same width.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Computes the binary value and assigns it to ``B`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class GrayToBinary(model):
        """Gray code -> binary:  B = G ^ (G >> 1) ^ (G >> 2) ^ ...   Terminals: GrayToBinary(ins, outs, width=None)"""
        def __init__(self, ins, outs, width=None):
            self.G = pins(self, 'G', ins, width, 'in')
            self.B = pins(self, 'B', outs, width, 'out')

        def digital(self):
            g = int(self.G)
            b = 0
            while g:
                b ^= g
                g >>= 1
            self.B <<= b
