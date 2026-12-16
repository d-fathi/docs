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
   :width: 336px

   Multiplexer symbol as displayed in the PyAMS application.

Description
-----------

This class implements a multiplexer with :math:`2^k` data inputs and k select inputs. The output is the data input chosen by the select bus:

.. math::

   Y = D[S]

For example with four data inputs ``d0`` to ``d3`` and two select bits ``s0`` (LSB) and ``s1``, the output is ``d0`` for S = 0, ``d1`` for S = 1, ``d2`` for S = 2 and ``d3`` for S = 3.

**Attributes**

* ``D`` (dsignal bus): The data inputs. Their number must be a power of two.
* ``S`` (dsignal bus): The select inputs, k = log2 of the number of data inputs, least significant bit first.
* ``Y`` (dsignal): The output.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Selects the bit ``D[S]`` and assigns it to ``Y`` after ``Tpd``.

The model gives an error when the number of inputs is not a power of two, or when the number of select bits does not match.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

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
