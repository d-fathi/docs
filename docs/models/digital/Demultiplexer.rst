Demultiplexer
=============

.. code-block:: python

    from pyams.models import Demultiplexer

    U1 = Demultiplexer("din", "sel", "outs")

Terminals
---------

``Demultiplexer(din, sel, outs, width=None)``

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

.. figure:: /_static/images/symbols/Demultiplexer_symbol.svg
   :alt: Demultiplexer symbol
   :align: center
   :width: 336px

   Demultiplexer symbol as displayed in the PyAMS application.

Description
-----------

This class implements a demultiplexer 1 to :math:`2^k`. The input bit goes to the output chosen by the select bus, and all the other outputs are 0:

.. math::

   Y = D_{in} \ll S

**Attributes**

* ``Din`` (dsignal): The input.
* ``S`` (dsignal bus): The select inputs, k bits, least significant bit first.
* ``Y`` (dsignal bus): The outputs. Their number is :math:`2^k`.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Assigns ``Din << S`` to ``Y`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class Demultiplexer(model):
        """
        Demultiplexer 1 : 2**k.  The input bit goes to the output chosen by the select
        bus, all other outputs are 0:   Y = Din << S

        Terminals: Demultiplexer(din, sel, outs, width=None)
            din   input node;  sel  select nodes (list of k) or a name
            outs  output nodes (list of 2**k) or a name + width (= number of outputs)
        """
        def __init__(self, din, sel, outs, width=None):
            self.Din = dsignal('in', din)
            self.Y = pins(self, 'Y', outs, width, 'out')
            k = _log2(len(self.Y), 'Demultiplexer')
            self.S = dsignal('in', list(sel)) if isinstance(sel, (list, tuple)) else dsignal('in', sel, width=k)
            if len(self.S) != k:
                raise ValueError('Demultiplexer: %d outputs need %d select bits' % (len(self.Y), k))

        def digital(self):
            self.Y <<= self.Din << self.S
