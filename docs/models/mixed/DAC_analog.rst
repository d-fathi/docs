DAC_analog
==========

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.

.. code-block:: python

    from pyams.models import DAC_analog

    X1 = DAC_analog(D, out)

.. code-block:: text

    N-bit digital-to-analog converter.

    Terminals (D, out):
        D    list of the N digital input nodes, D[0] = LSB ... D[N-1] = MSB,
             e.g. ["D0", "D1", "D2", "D3", "D4", "D5", "D6", "D7"] (8 bits).
             In the schematic this is a bus pin named D[0:7] wired to a bus
             named D[0:7]; the editor writes the list of its nodes.
        out  analog output (against ground).

    A node is a logic 1 when its voltage is above the threshold Vth (a smooth
    transition of width Vw is used, so the Newton iteration never meets a
    discontinuity).  The inputs draw no current.  With the code

        code = b0 + 2 b1 + 4 b2 + ... + 2^(N-1) b(N-1)

    the output is  Vout = Vref * code / 2^N  (so the full scale is
    Vref * (1 - 2^-N)), delivered through the output resistance Ro:

        Io = (Vo - Vout) / Ro

    Attributes:
        Vo (signal): output voltage against ground.
        Io (signal): output current from the output node to ground.
        Vref (param): reference (full-scale) voltage (default 5 V).
        Vth (param): logic threshold of the inputs (default 2.5 V).
        Vw (param): width of the logic transition (default 0.05 V).
        Ro (param): output resistance (default 1 ohm).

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
     - Logic threshold of the inputs
   * - ``Vw``
     - ``0.05``
     - V
     - Width of the logic transition
   * - ``Ro``
     - ``1.0``
     - Ω
     - Output resistance
