Binary to Gray
==============

.. code-block:: python

    from pyams.models import BinaryToGray

    U1 = BinaryToGray("ins", "outs")

Terminals
---------

``BinaryToGray(ins, outs, width=None)``

Parameters
----------

This model has no parameters.

Symbol
------

.. figure:: /_static/images/symbols/BinarytoGray_symbol.svg
   :alt: Binary to Gray symbol
   :align: center
   :width: 361px

   Binary to Gray symbol as displayed in the PyAMS application.

Description
-----------

This class converts a binary code into a Gray code. In the Gray code two successive values differ by only one bit, which avoids false intermediate values when several bits change together (for example in position encoders).

.. math::

   G = B \oplus (B \gg 1)

For 3 bits the codes 0 to 7 become 000, 001, 011, 010, 110, 111, 101, 100.

**Attributes**

* ``B`` (dsignal bus): The binary input, least significant bit first.
* ``G`` (dsignal bus): The Gray output, with the same width.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Computes :math:`B \oplus (B \gg 1)` and assigns it to ``G`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class BinaryToGray(model):
        """Binary -> Gray code:  G = B ^ (B >> 1).   Terminals: BinaryToGray(ins, outs, width=None)"""
        def __init__(self, ins, outs, width=None):
            self.B = pins(self, 'B', ins, width, 'in')
            self.G = pins(self, 'G', outs, width, 'out')

        def digital(self):
            b = int(self.B)
            self.G <<= b ^ (b >> 1)
