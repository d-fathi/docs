DAC_clocked
===========

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.

.. code-block:: python

    from pyams.models import DAC_clocked

    X1 = DAC_clocked(D, clk, out)

.. code-block:: text

    N-bit digital-to-analog converter with an input register: the digital
    input is captured on the rising edge of a clock and the output is held
    until the next edge.

    Terminals (D, clk, out):
        D    list of the N digital input nodes, D[0] = LSB ... D[N-1] = MSB,
             e.g. ["D0", "D1", "D2", "D3", "D4", "D5", "D6", "D7"].
             In the schematic this is a bus pin named D[0:7].
        clk  clock input (against ground).
        out  analog output (against ground).
    The inputs and the clock draw no current.

    At the rising edge of the clock (clk crosses Vth upwards) every input
    node is read (a logic 1 above the level Vlogic) and the code is stored:

        code = b0 + 2 b1 + ... + 2^(N-1) b(N-1)
        Vout = Vref * code / 2^N     through Ro, with the time constant Tau

    The inputs are read at the instant of the edge (linear interpolation
    between the two accepted points around it), i.e. before the outputs of
    the circuit driving the bus have reacted to this same edge.  As for the
    ADC_clocked model, the clock needs a finite rise time and the time step
    must be small enough to follow it (option max_step of the analysis).

    Attributes:
        Vo (signal): output voltage.  Io (signal): output current.
        Vref (param): reference (full-scale) voltage (default 5 V).
        Vth (param): clock threshold (default 2.5 V).
        Vlogic (param): logic threshold of the inputs (default 2.5 V).
        Ro (param): output resistance (default 1 ohm).
        Tau (param): output time constant (default 10 ns).

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vref``
     - ``5.0``
     - V
     - Reference (full-scale) voltage
   * - ``Vth``
     - ``2.5``
     - V
     - Clock threshold
   * - ``Vlogic``
     - ``2.5``
     - V
     - Logic threshold of the inputs
   * - ``Ro``
     - ``1.0``
     - Ω
     - Output resistance
   * - ``Tau``
     - ``1e-08``
     - s
     - Output time constant
