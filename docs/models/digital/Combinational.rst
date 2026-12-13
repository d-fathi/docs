Combinational
=============

Multiplexer
-----------

.. code-block:: python

    from pyams.models import Multiplexer

    X1 = Multiplexer(ins, sel, y, width=None)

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

Demultiplexer
-------------

.. code-block:: python

    from pyams.models import Demultiplexer

    X1 = Demultiplexer(din, sel, outs, width=None)

.. code-block:: text

    Demultiplexer 1 : 2**k.  The input bit goes to the output chosen by the select
    bus, all other outputs are 0:   Y = Din << S

    Terminals: Demultiplexer(din, sel, outs, width=None)
        din   input node;  sel  select nodes (list of k) or a name
        outs  output nodes (list of 2**k) or a name + width (= number of outputs)

Decoder
-------

.. code-block:: python

    from pyams.models import Decoder

    X1 = Decoder(ins, outs, en=None, width=None)

.. code-block:: text

    n -> 2**n decoder: output number A is 1, all the others 0 (one-hot):  Y = 1 << A.
    With the enable pin (optional) at 0 every output is inactive.

    Terminals: Decoder(ins, outs, en=None, width=None)
        ins   input nodes (list of n, LSB first) or a name + width (= n)
        outs  output nodes (list of 2**n) or a name
        en    enable (active high), optional
    Parameter: Low  1 = active-low outputs (selected output 0, the others 1)   (0)

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Low``
     - ``0.0``
     - –
     - 1 = active-low outputs

PriorityEncoder
---------------

.. code-block:: python

    from pyams.models import PriorityEncoder

    X1 = PriorityEncoder(ins, outs, valid=None, width=None)

.. code-block:: text

    Priority encoder 2**k -> k: Q is the number of the highest input that is 1
    (Q = 0 when no input is 1); the optional output Valid is 1 when any input is 1.

    Terminals: PriorityEncoder(ins, outs, valid=None, width=None)
        ins   input nodes (list) or a name + width;  outs  k output nodes or a name

MagnitudeComparator
-------------------

.. code-block:: python

    from pyams.models import MagnitudeComparator

    X1 = MagnitudeComparator(a, b, gt=None, eq=None, lt=None, width=None)

.. code-block:: text

    Magnitude comparator of two buses A and B:  Gt = (A > B),  Eq = (A == B),  Lt = (A < B).
    Any of the three outputs may be left out (None).

    Terminals: MagnitudeComparator(a, b, gt=None, eq=None, lt=None, width=None)
        a, b  bus nodes (lists of the same length) or names + width

ParityGenerator
---------------

.. code-block:: python

    from pyams.models import ParityGenerator

    X1 = ParityGenerator(ins, y, width=None)

.. code-block:: text

    Parity bit of a bus: Y = XOR of all bits (even parity: the total number of ones
    including Y is even).  Parameter Odd = 1 gives the odd-parity bit (Y inverted).

    Terminals: ParityGenerator(ins, y, width=None)

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Odd``
     - ``0.0``
     - –
     - 1 = odd parity

BinaryToGray
------------

.. code-block:: python

    from pyams.models import BinaryToGray

    X1 = BinaryToGray(ins, outs, width=None)

.. code-block:: text

    Binary -> Gray code:  G = B ^ (B >> 1).   Terminals: BinaryToGray(ins, outs, width=None)

GrayToBinary
------------

.. code-block:: python

    from pyams.models import GrayToBinary

    X1 = GrayToBinary(ins, outs, width=None)

.. code-block:: text

    Gray code -> binary:  B = G ^ (G >> 1) ^ (G >> 2) ^ ...   Terminals: GrayToBinary(ins, outs, width=None)

SevenSegmentDecoder
-------------------

.. code-block:: python

    from pyams.models import SevenSegmentDecoder

    X1 = SevenSegmentDecoder(ins, outs, width=None)

.. code-block:: text

    BCD / hexadecimal -> seven-segment decoder.  Input: 4 bits (0..15); outputs a, b, c, d, e, f, g
    (a = top, then clockwise, g = middle).  Digits 0-9 and A b C d E F (hex).

    Terminals: SevenSegmentDecoder(ins, outs, width=None)
        ins   4 input nodes (list, LSB first) or a name;  outs  7 nodes (a ... g) or a name
    Parameter: Low  1 = active-low segments (common anode)   (0)

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Low``
     - ``0.0``
     - –
     - 1 = active-low segments
