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

.. code-block:: text

    Binary -> Gray code:  G = B ^ (B >> 1).   Terminals: BinaryToGray(ins, outs, width=None)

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
