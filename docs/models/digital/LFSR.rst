LFSR
====

.. code-block:: python

    from pyams.models import LFSR

    U1 = LFSR("clk", "outs")

Terminals
---------

``LFSR(clk, outs, rst=None, width=None)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ic``
     - 1.0
     - –
     - Seed (not 0)
   * - ``Taps``
     - 0.0
     - –
     - Tap mask (0 = maximum-length default)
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

.. figure:: /_static/images/symbols/LFSR_symbol.svg
   :alt: LFSR symbol
   :align: center
   :width: 351px

   LFSR symbol as displayed in the PyAMS application.

Description
-----------

This class implements a linear feedback shift register (LFSR) of the Fibonacci type. It produces a pseudo-random sequence of bits, often used as a test pattern generator.

On each rising edge of the clock the register shifts by one place, and the new bit is the parity (XOR) of the bits selected by the tap mask:

.. math::

   Q^{+} = \big( (Q \ll 1) \,|\, \mathrm{parity}(Q \,\&\, Taps) \big) \,\&\, (2^N - 1)

With ``Taps`` = 0 the model uses default taps that give the maximum period :math:`2^N - 1` for N from 2 to 16. The all-zero state is never reached, so the seed must not be 0.

**Attributes**

* ``Clk`` (dsignal): Clock; the register reacts to its rising edge.
* ``Q`` (dsignal bus): The register, ``Q[0]`` is the newest bit.
* ``Rst`` (dsignal): Optional asynchronous reset: it loads the seed again.
* ``Ic`` (param): Seed, default 1. It must not be 0.
* ``Taps`` (param): Tap mask, default 0 (maximum-length default taps). A model with a width that has no default taps gives an error if ``Taps`` is 0.
* ``Tpd``, ``Voh``, ``Vol``, ``Vil``, ``Vih``, ``Rout``, ``Cout`` (param): The logic family.

**Methods**

* ``digital_reset()``: Loads the seed.
* ``digital()``: On the rising edge of ``Clk`` it shifts and assigns the result to ``Q`` after ``Tpd``; on ``Rst`` it loads the seed.

Like every digital model of PyAMS it is event driven: ``digital()`` runs when an input changes, and the result is applied after the propagation delay ``Tpd`` with a non-blocking assignment (``<<=``). The output is driven through the output resistance ``Rout`` with the output capacitance ``Cout``, so an edge is not instantaneous. The levels (``Voh``, ``Vol``) and the input thresholds (``Vil``, ``Vih``, fractions of the swing ``Voh - Vol``) are the logic family shared by all digital models (see :doc:`/modeling`).

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal
    from ._digital import pins


    class LFSR(model):
        """
        Linear-feedback shift register (Fibonacci type), a pseudo-random sequence generator.  On the
        rising edge of Clk the register shifts left and the new bit 0 is the XOR of the tapped bits:

            Q+ = ((Q << 1) | parity(Q & Taps)) & (2**N - 1)

        With the default taps the sequence has the maximum period 2**N - 1 (N = 2 ... 16); the all-zero
        state is never reached, so the seed Ic must not be 0.

        Terminals: LFSR(clk, outs, rst=None, width=None)
            outs  output nodes (list, LSB first) or a name + width;  rst  asynchronous load of the seed (optional)
        Parameters:
            Ic    seed (integer, not 0)                              1
            Taps  feedback tap mask (bit i = Q[i]); 0 = default maximum-length taps   0
        """
        _TAPS = {2: (1, 0), 3: (2, 1), 4: (3, 2), 5: (4, 2), 6: (5, 4), 7: (6, 5), 8: (7, 5, 4, 3),
                 9: (8, 4), 10: (9, 6), 11: (10, 8), 12: (11, 10, 9, 3), 13: (12, 11, 10, 7),
                 14: (13, 12, 11, 1), 15: (14, 13), 16: (15, 14, 12, 3)}

        def __init__(self, clk, outs, rst=None, width=None):
            self.Clk = dsignal('in', clk)
            self.Q = pins(self, 'Q', outs, width, 'out')
            self._rst = rst is not None
            if self._rst:
                self.Rst = dsignal('in', rst)
            self.Ic = param(1.0, ' ', 'Seed (not 0)')
            self.Taps = param(0.0, ' ', 'Tap mask (0 = maximum-length default)')

        def _mask(self):
            t = int(float(self.Taps))
            if t:
                return t
            n = len(self.Q)
            if n not in self._TAPS:
                raise ValueError('LFSR: no default taps for %d bits, set the parameter Taps' % n)
            return sum(1 << b for b in self._TAPS[n])

        def digital_reset(self):
            self.Q.reset(int(float(self.Ic)))

        def digital(self):
            edge = self.Clk.rising
            if self._rst and self.Rst:
                self.Q <<= int(float(self.Ic))
            elif edge:
                fb = bin(int(self.Q) & self._mask()).count('1') & 1
                self.Q <<= (self.Q << 1) | fb
