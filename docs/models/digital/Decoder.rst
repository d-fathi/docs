Decoder
=======

.. code-block:: python

    from pyams.models import Decoder

    U1 = Decoder("ins", "outs")

Terminals
---------

``Decoder(ins, outs, en=None, width=None)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Low``
     - 0.0
     - –
     - 1 = active-low outputs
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

.. figure:: /_static/images/symbols/Decoder_symbol.svg
   :alt: Decoder symbol
   :align: center
   :width: 361px

   Decoder symbol as displayed in the PyAMS application.

Description
-----------

This class implements an n to :math:`2^n` decoder. The output whose number is the value of the input is active and all the others are inactive (one-hot code):

.. math::

   Y = 1 \ll A

For example a 2-bit input with A = 2 gives Y = 0100 (the output ``y2`` is 1). With the optional enable input at 0, every output is inactive.

**Attributes**

* ``A`` (dsignal bus): The address inputs, n bits, least significant bit first.
* ``Y`` (dsignal bus): The outputs, :math:`2^n` of them.
* ``En`` (dsignal): Optional enable, active high.
* ``Low`` (param): 1 for active-low outputs (the selected output is 0 and the others are 1), default 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital_reset()``: Puts the outputs in the inactive state at the start.
* ``digital()``: Computes the one-hot code (inverted if ``Low`` is 1) and assigns it to ``Y`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class Decoder(model):
        """
        n -> 2**n decoder: output number A is 1, all the others 0 (one-hot):  Y = 1 << A.
        With the enable pin (optional) at 0 every output is inactive.

        Terminals: Decoder(ins, outs, en=None, width=None)
            ins   input nodes (list of n, LSB first) or a name + width (= n)
            outs  output nodes (list of 2**n) or a name
            en    enable (active high), optional
        Parameter: Low  1 = active-low outputs (selected output 0, the others 1)   (0)
        """
        def __init__(self, ins, outs, en=None, width=None):
            self.A = pins(self, 'A', ins, width, 'in')
            n = len(self.A)
            self.Y = dsignal('out', list(outs)) if isinstance(outs, (list, tuple)) else dsignal('out', outs, width=1 << n)
            if len(self.Y) != 1 << n:
                raise ValueError('Decoder: %d inputs need %d outputs' % (n, 1 << n))
            self._has_en = en is not None
            if self._has_en:
                self.En = dsignal('in', en)
            self.Low = param(0.0, ' ', '1 = active-low outputs')

        def digital_reset(self):
            self.Y.reset(self._code(0))

        def _code(self, v):
            full = (1 << len(self.Y)) - 1
            return full ^ v if float(self.Low) > 0.5 else v

        def digital(self):
            on = (self.En if self._has_en else 1)
            self.Y <<= self._code((1 << int(self.A)) if on else 0)
