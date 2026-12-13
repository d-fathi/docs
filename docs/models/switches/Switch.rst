Switch
======

.. code-block:: python

    from pyams.models import Switch

    X1 = Switch(p, n, cp, cn)

.. code-block:: text

    Voltage-controlled switch: closed (resistance Ron) when the control voltage
    Vc = V(cp) - V(cn) is above the threshold Vt, open (resistance Roff) otherwise.

        p ----o   o---- n           Vc = V(cp, cn)
               \
                 Vc

    To keep Newton's method and the time step well behaved the change from Roff
    to Ron is not an instantaneous jump but a very steep smooth transition of
    width Vw around Vt (the conductance is interpolated on a logarithmic scale):

        s = 0.5 (1 + tanh((Vc - Vt) / Vw))            0 = open, 1 = closed
        G = Goff^(1 - s) * Gon^s ,   I = G (V(p) - V(n)),   Gon = 1/Ron, Goff = 1/Roff

    Outside |Vc - Vt| > 5 Vw the switch is closed or open to better than 0.01 %.

    Terminals: Switch(p, n, cp, cn)
    Parameters:
        Vt    threshold voltage (V)                       0.5
        Vw    width of the transition (V), small = abrupt   1e-3
        Ron   closed resistance (ohm)                     1e-3
        Roff  open resistance (ohm)                       1e9

    Live simulation:  live() writes the state to the parameter `act` (1 = closed,
    i.e. Vc >= Vt) for the widgets of the symbol (Automatic switch).  It is only
    called by the Live simulation and does not change any other analysis.

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vt``
     - ``0.5``
     - V
     - Threshold of the control voltage
   * - ``Vw``
     - ``0.001``
     - V
     - Width of the smooth transition
   * - ``Ron``
     - ``0.001``
     - Ω
     - Closed resistance
   * - ``Roff``
     - ``1000000000.0``
     - Ω
     - Open resistance
   * - ``act``
     - ``0.0``
     - –
     - State for the Live widgets: 1 = closed (written by live())
