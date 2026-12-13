ADC_clocked
===========

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.

.. code-block:: python

    from pyams.models import ADC_clocked

    X1 = ADC_clocked(ain, clk, D)

.. code-block:: text

    N-bit analog-to-digital converter that samples its input on the rising
    edge of a clock (a sample-and-hold ADC).

    Terminals (ain, clk, D):
        ain  analog input (against ground); draws no current.
        clk  clock input (against ground); draws no current.
        D    list of the N digital output nodes, D[0] = LSB ... D[N-1] = MSB,
             e.g. ["D0", "D1", "D2", "D3", "D4", "D5", "D6", "D7"].
             In the schematic this is a bus pin named D[0:7].

    At every rising edge of the clock (clk crosses the threshold Vth upwards)
    the input is sampled:

        code = floor(Vin / Vref * 2^N),  limited to 0 ... 2^N - 1

    and the code is held until the next edge.  The outputs are driven to
    Voh / Vol through the output resistance Ro, with the time constant Tau
    (the delay of the outputs after the edge).

    The state changes only when a time point is accepted.  The input is
    taken at the moment the clock crosses Vth (linear interpolation between
    the two accepted points around the edge), so the sampling instant does
    not depend on the size of the time step; but the clock needs a finite
    rise time and the step must be small enough to follow it (use the option
    max_step of the analysis, e.g. 1/20 of the clock period).

    Attributes:
        Vi (signal): analog input voltage.   Vc (signal): clock voltage.
        Vref (param): full-scale voltage (default 5 V).
        Vth (param): clock threshold (default 2.5 V).
        Voh, Vol (param): output levels of a 1 and a 0 (default 5 V, 0 V).
        Ro (param): output resistance (default 100 ohm).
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
     - Full-scale voltage
   * - ``Vth``
     - ``2.5``
     - V
     - Clock threshold
   * - ``Voh``
     - ``5.0``
     - V
     - Output level of a 1
   * - ``Vol``
     - ``0.0``
     - V
     - Output level of a 0
   * - ``Ro``
     - ``100.0``
     - Ω
     - Output resistance
   * - ``Tau``
     - ``1e-08``
     - s
     - Output time constant
