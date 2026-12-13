Multiplexer
===========

.. code-block:: python

    from pyams.models import Multiplexer

    U1 = Multiplexer("ins", "sel", "y")

Terminals
---------

``Multiplexer(ins, sel, y, width=None)``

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

.. figure:: /_static/images/symbols/Multiplexer_symbol.svg
   :alt: Multiplexer symbol
   :align: center
   :width: 349px

   Multiplexer symbol as displayed in the PyAMS application.

Description
-----------

.. code-block:: text

    Multiplexer 2**k : 1.  The output is the data input selected by the select bus:

        Y = D[S]            (Y <<= (D >> S) & 1)

        M = Multiplexer(["d0", "d1", "d2", "d3"], ["s0", "s1"], "y")      # 4:1
        M = Multiplexer("d", "s", "y", width=8)                           # 8:1, nodes d[0..7], s[0..2]

    Terminals: Multiplexer(ins, sel, y, width=None)
        ins   data input nodes (list, LSB = input 0) or a name + width (number of inputs)
        sel   select nodes (list of k = log2(inputs) nodes) or a name
        y     output node
    Delay and levels: the logic family of dsignal (Tpd, Voh, ...).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class Multiplexer(model):
        """
        Multiplexer 2**k : 1.  The output is the data input selected by the select bus:

            Y = D[S]            (Y <<= (D >> S) & 1)

            M = Multiplexer(["d0", "d1", "d2", "d3"], ["s0", "s1"], "y")      # 4:1
            M = Multiplexer("d", "s", "y", width=8)                           # 8:1, nodes d[0..7], s[0..2]

        Terminals: Multiplexer(ins, sel, y, width=None)
            ins   data input nodes (list, LSB = input 0) or a name + width (number of inputs)
            sel   select nodes (list of k = log2(inputs) nodes) or a name
            y     output node
        Delay and levels: the logic family of dsignal (Tpd, Voh, ...).
        """
        def __init__(self, ins, sel, y, width=None):
            self.D = pins(self, 'D', ins, width, 'in')
            k = _log2(len(self.D), 'Multiplexer')
            self.S = dsignal('in', list(sel)) if isinstance(sel, (list, tuple)) else dsignal('in', sel, width=k)
            if len(self.S) != k:
                raise ValueError('Multiplexer: %d inputs need %d select bits' % (len(self.D), k))
            self.Y = dsignal('out', y)

        def digital(self):
            self.Y <<= (self.D >> self.S) & 1
