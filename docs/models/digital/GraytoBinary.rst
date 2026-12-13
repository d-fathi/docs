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

.. code-block:: text

    Gray code -> binary:  B = G ^ (G >> 1) ^ (G >> 2) ^ ...   Terminals: GrayToBinary(ins, outs, width=None)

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
