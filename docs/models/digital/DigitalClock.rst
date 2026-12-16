Digital Clock
=============

.. code-block:: python

    from pyams.models import DigitalClock

    U1 = DigitalClock("out")
    U1.setParams("Freq=1MEG Duty=0.5 Td=0")

Terminals
---------

``DigitalClock(out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Freq``
     - 1000000.0
     - Hz
     - Frequency
   * - ``Duty``
     - 0.5
     - –
     - Duty cycle (fraction of the period at 1)
   * - ``Td``
     - 0.0
     - s
     - Delay of the first rising edge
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

The symbol of the application sets ``Freq=1MEG Duty=0.5 Td=0``.

The last seven parameters are the logic family, shared by all digital models (see :doc:`/modeling`).

Symbol
------

.. figure:: /_static/images/symbols/DigitalClock_symbol.svg
   :alt: Digital Clock symbol
   :align: center
   :width: 270px

   Digital Clock symbol as displayed in the PyAMS application.

Description
-----------

This class implements a digital clock generator: a periodic logic signal with adjustable frequency, duty cycle and start delay.

The output is low until the delay ``Td``. Then each period of length :math:`T = 1/f` starts with a high level of duration :math:`Duty \cdot T`, followed by a low level for the rest of the period:

.. math::

   t_{high} = \frac{Duty}{Freq}, \qquad t_{low} = \frac{1 - Duty}{Freq}

**Attributes**

* ``Out`` (dsignal): The clock output.
* ``Freq`` (param): Frequency in Hz, default 1 MHz.
* ``Duty`` (param): Fraction of the period at the high level, default 0.5.
* ``Td`` (param): Delay of the first rising edge in seconds, default 0.
* ``Voh``, ``Vol``, ``Rout``, ``Cout``, ``Tpd`` (param): Levels and output stage of the logic family.

**Methods**

* ``digital_reset()``: Puts the output low at the start of the simulation.
* ``digital()``: Schedules the next edge. The edges are events at exact times (``at``), so the simulator lands on them whatever the time step is.

The clock drives the ``Clk`` pins of the flip-flops, counters and registers.

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, param, dsignal


    class DigitalClock(model):
        """
        Square-wave clock: low until Td, then high for Duty / Freq, low for the
        rest of the period, and so on.  The edges are scheduled events, so the
        simulator lands on them exactly whatever the time step.

        Terminals: DigitalClock(out)
        Parameters: Freq (Hz, 1 MHz), Duty (0..1, 0.5), Td (s, 0) and the logic
        family of dsignal (Voh, Vol, Rout, Cout).
        """
        def __init__(self, out):
            self.Out = dsignal('out', out)
            self.Freq = param(1.0e6, 'Hz', 'Frequency')
            self.Duty = param(0.5, ' ', 'Duty cycle (fraction of the period at 1)')
            self.Td = param(0.0, 's', 'Delay of the first rising edge')
            self._k = 0
            self._armed = False

        def digital_reset(self):
            self._k = 0
            self._armed = False

        def _edge_time(self, k):
            T = 1.0 / float(self.Freq)
            return float(self.Td) + (k // 2) * T + (k % 2) * float(self.Duty) * T

        def _toggle(self, t):
            self.Out.value = 1 - int(self.Out)
            self._k += 1
            self.at(self._edge_time(self._k), self._toggle)

        def digital(self):
            if not self._armed:
                self._armed = True
                self.at(self._edge_time(0), self._toggle)
