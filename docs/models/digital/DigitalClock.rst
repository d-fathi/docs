DigitalClock
============

.. code-block:: python

    from pyams.models import DigitalClock

    X1 = DigitalClock(out)

.. code-block:: text

    Square-wave clock: low until Td, then high for Duty / Freq, low for the
    rest of the period, and so on.  The edges are scheduled events, so the
    simulator lands on them exactly whatever the time step.

    Terminals: DigitalClock(out)
    Parameters: Freq (Hz, 1 MHz), Duty (0..1, 0.5), Td (s, 0) and the logic
    family of dsignal (Voh, Vol, Rout, Cout).

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Freq``
     - ``1000000.0``
     - Hz
     - Frequency
   * - ``Duty``
     - ``0.5``
     - –
     - Duty cycle (fraction of the period at 1)
   * - ``Td``
     - ``0.0``
     - s
     - Delay of the first rising edge
