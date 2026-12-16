Parity Generator
================

.. code-block:: python

    from pyams.models import ParityGenerator

    U1 = ParityGenerator("ins", "y")

Terminals
---------

``ParityGenerator(ins, y, width=None)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Odd``
     - 0.0
     - –
     - 1 = odd parity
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

.. figure:: /_static/images/symbols/ParityGenerator_symbol.svg
   :alt: Parity Generator symbol
   :align: center
   :width: 349px

   Parity Generator symbol as displayed in the PyAMS application.

Description
-----------

This class implements a parity generator for a bus of N bits. The output is the XOR of all the bits, which is the even-parity bit: the total number of ones, including ``Y``, is even.

.. math::

   Y = D_0 \oplus D_1 \oplus \dots \oplus D_{N-1}

With ``Odd`` = 1 the output is inverted and gives the odd-parity bit. A receiver finds a single-bit error when the parity computed over the data and the received bit is not the expected one.

**Attributes**

* ``D`` (dsignal bus): The data bits.
* ``Y`` (dsignal): The parity bit.
* ``Odd`` (param): 1 for odd parity, default 0 (even parity).
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital()``: Counts the ones of ``D``, takes the parity (inverted if ``Odd`` is 1) and assigns it to ``Y`` after ``Tpd``.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class ParityGenerator(model):
        """
        Parity bit of a bus: Y = XOR of all bits (even parity: the total number of ones
        including Y is even).  Parameter Odd = 1 gives the odd-parity bit (Y inverted).

        Terminals: ParityGenerator(ins, y, width=None)
        """
        def __init__(self, ins, y, width=None):
            self.D = pins(self, 'D', ins, width, 'in')
            self.Y = dsignal('out', y)
            self.Odd = param(0.0, ' ', '1 = odd parity')

        def digital(self):
            p = bin(int(self.D)).count('1') & 1
            self.Y <<= p ^ (1 if float(self.Odd) > 0.5 else 0)
