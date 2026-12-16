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
   :width: 336px

   Priority Encoder symbol as displayed in the PyAMS application.

Description
-----------

This class implements a priority encoder :math:`2^k` to k. The output is the number of the highest input that is 1; when several inputs are 1 the highest one wins:

.. math::

   Q = \lfloor \log_2 D \rfloor \quad (Q = 0 \text{ when no input is } 1)

The optional output ``Valid`` is 1 when at least one input is 1. It makes it possible to tell "input 0 is active" from "no input is active", since Q is 0 in both cases.

**Attributes**

* ``D`` (dsignal bus): The inputs. Their number must be a power of two.
* ``Q`` (dsignal bus): The code of the highest active input, k bits.
* ``Valid`` (dsignal): Optional output, 1 when any input is 1.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Finds the highest bit set in ``D`` and assigns its number to ``Q`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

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
