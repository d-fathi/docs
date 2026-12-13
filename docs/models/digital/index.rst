Digital
=======

Logic gates, latches, flip-flops, registers, counters and combinational blocks. Every bit is an analog node, so digital models connect directly to analog ones.

A digital pin is a ``dsignal``: one bit, or a bus of ``width`` bits (bit 0 is the least significant bit).
Every bit is an analog node of the circuit, so a digital output can drive resistors, diodes or op-amps, and an analog
node can drive a digital input. The logic is written in the ``digital()`` method (see :doc:`/modeling`).

**Logic family.** The first ``dsignal`` of a model gives it the parameters ``Voh``, ``Vol``, ``Vil``, ``Vih``,
``Rout``, ``Cout`` and ``Tpd``:

* an input bit is read with the thresholds ``Vil`` and ``Vih`` (with hysteresis);
* an output bit is driven through a Thevenin stage (``Rout``, ``Cout``) towards ``Vol`` or ``Voh``, after the delay ``Tpd``.

The logic is binary only: there is no unknown (X) or high-impedance (Z) value, and no ``inout`` direction.

.. toctree::
   :maxdepth: 1

   Gates
   Gates3
   Latches
   FlipFlops
   Registers
   ShiftRegister
   Counter
   Arithmetic
   Combinational
   DigitalClock
