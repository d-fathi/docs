ADC_analog
==========

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.

.. code-block:: python

    from pyams.models import ADC_analog

    X1 = ADC_analog(ain, D)

.. code-block:: text

    N-bit analog-to-digital converter (ideal, continuous-time, flash type).

    Terminals (ain, D):
        ain  analog input (against ground); it draws no current.
        D    list of the N digital output nodes, D[0] = LSB ... D[N-1] = MSB,
             e.g. ["D0", "D1", "D2", "D3", "D4", "D5", "D6", "D7"] (8 bits).
             In the schematic this is a bus pin named D[0:7] wired to a bus
             named D[0:7]; the editor writes the list of its nodes.

    The code follows the input at once:

        code = floor(Vin / Vref * 2^N),  limited to 0 ... 2^N - 1

    and every output node is driven to Voh (bit = 1) or Vol (bit = 0) through
    the output resistance Ro.  The bits change over a small window (Vw, in
    LSB) around each code transition, which keeps the model smooth for the
    Newton iteration.

    Attributes:
        Vi (signal): analog input voltage against ground.
        Vref (param): full-scale voltage (default 5 V): 1 LSB = Vref / 2^N.
        Voh (param): output level of a 1 (default 5 V).
        Vol (param): output level of a 0 (default 0 V).
        Vw (param): width of the code transition, in LSB (default 0.02).
        Ro (param): output resistance of every output (default 100 ohm).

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
   * - ``Voh``
     - ``5.0``
     - V
     - Output level of a 1
   * - ``Vol``
     - ``0.0``
     - V
     - Output level of a 0
   * - ``Vw``
     - ``0.02``
     - LSB
     - Width of the code transition
   * - ``Ro``
     - ``100.0``
     - Ω
     - Output resistance
