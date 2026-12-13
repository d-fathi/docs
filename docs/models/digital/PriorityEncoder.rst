Priority Encoder
================

.. code-block:: python

    from pyams.models import PriorityEncoder

    U1 = PriorityEncoder("ins", "outs")

Terminals
---------

``PriorityEncoder(ins, outs, valid=None, width=None)``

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

.. figure:: /_static/images/symbols/PriorityEncoder_symbol.svg
   :alt: Priority Encoder symbol
   :align: center
   :width: 361px

   Priority Encoder symbol as displayed in the PyAMS application.

Description
-----------

.. code-block:: text

    Priority encoder 2**k -> k: Q is the number of the highest input that is 1
    (Q = 0 when no input is 1); the optional output Valid is 1 when any input is 1.

    Terminals: PriorityEncoder(ins, outs, valid=None, width=None)
        ins   input nodes (list) or a name + width;  outs  k output nodes or a name

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class PriorityEncoder(model):
        """
        Priority encoder 2**k -> k: Q is the number of the highest input that is 1
        (Q = 0 when no input is 1); the optional output Valid is 1 when any input is 1.

        Terminals: PriorityEncoder(ins, outs, valid=None, width=None)
            ins   input nodes (list) or a name + width;  outs  k output nodes or a name
        """
        def __init__(self, ins, outs, valid=None, width=None):
            self.D = pins(self, 'D', ins, width, 'in')
            k = _log2(len(self.D), 'PriorityEncoder')
            self.Q = dsignal('out', list(outs)) if isinstance(outs, (list, tuple)) else dsignal('out', outs, width=k)
            if len(self.Q) != k:
                raise ValueError('PriorityEncoder: %d inputs need %d outputs' % (len(self.D), k))
            self._has_v = valid is not None
            if self._has_v:
                self.Valid = dsignal('out', valid)

        def digital(self):
            v = int(self.D)
            self.Q <<= max(v.bit_length() - 1, 0)
            if self._has_v:
                self.Valid <<= 1 if v else 0
