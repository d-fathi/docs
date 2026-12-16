Seven Segment Decoder
=====================

.. code-block:: python

    from pyams.models import SevenSegmentDecoder

    U1 = SevenSegmentDecoder("ins", "outs")

Terminals
---------

``SevenSegmentDecoder(ins, outs, width=None)``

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
     - 1 = active-low segments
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

.. figure:: /_static/images/symbols/SevenSegmentDecoder_symbol.svg
   :alt: Seven Segment Decoder symbol
   :align: center
   :width: 369px

   Seven Segment Decoder symbol as displayed in the PyAMS application.

Description
-----------

This class implements a decoder for a seven-segment display. The input is a 4-bit number (0 to 15) and the outputs are the segments ``a`` to ``g``: ``a`` is the top segment, then the letters follow clockwise, and ``g`` is the middle one.

The digits 0 to 9 are shown as numbers, and 10 to 15 as the hexadecimal letters A, b, C, d, E, F.

.. list-table::
   :header-rows: 1

   * - Input
     - Segments on
   * - 0
     - a b c d e f
   * - 1
     - b c
   * - 2
     - a b d e g
   * - 3
     - a b c d g
   * - 4
     - b c f g
   * - 5
     - a c d f g
   * - 6
     - a c d e f g
   * - 7
     - a b c
   * - 8
     - a b c d e f g
   * - 9
     - a b c d f g

**Attributes**

* ``D`` (dsignal bus): The 4 input bits, least significant bit first.
* ``Y`` (dsignal bus): The 7 outputs, ``a`` to ``g``.
* ``Low`` (param): 1 for active-low segments (common-anode displays), default 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Looks up the segment pattern of the input (inverted if ``Low`` is 1) and assigns it to ``Y`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class SevenSegmentDecoder(model):
        """
        BCD / hexadecimal -> seven-segment decoder.  Input: 4 bits (0..15); outputs a, b, c, d, e, f, g
        (a = top, then clockwise, g = middle).  Digits 0-9 and A b C d E F (hex).

        Terminals: SevenSegmentDecoder(ins, outs, width=None)
            ins   4 input nodes (list, LSB first) or a name;  outs  7 nodes (a ... g) or a name
        Parameter: Low  1 = active-low segments (common anode)   (0)
        """
        SEG = (0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07,
               0x7F, 0x6F, 0x77, 0x7C, 0x39, 0x5E, 0x79, 0x71)     # bit0 = a ... bit6 = g

        def __init__(self, ins, outs, width=None):
            self.D = pins(self, 'D', ins, width, 'in') if isinstance(ins, (list, tuple)) else dsignal('in', ins, width=4)
            self.Y = dsignal('out', list(outs)) if isinstance(outs, (list, tuple)) else dsignal('out', outs, width=7)
            if len(self.D) != 4 or len(self.Y) != 7:
                raise ValueError('SevenSegmentDecoder needs 4 input bits and 7 outputs')
            self.Low = param(0.0, ' ', '1 = active-low segments')

        def digital(self):
            v = self.SEG[int(self.D) & 15]
            self.Y <<= (v ^ 0x7F) if float(self.Low) > 0.5 else v
