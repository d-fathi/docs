SwitchV
=======

.. code-block:: python

    from pyams.models import SwitchV

    X1 = SwitchV(p, n, cp, cn)

.. code-block:: text

    Voltage-controlled switch that is an ideal short circuit when closed:
    while Vc = V(cp) - V(cn) is above the threshold Vt, p and n are joined by a
    0 V voltage source (V(p) - V(n) = 0 exactly, zero resistance); otherwise the
    branch is removed (open circuit: the branch current is zero).

    The branch current is an unknown of the circuit (like the current of a
    voltage source), so it is also available as the signal ``I`` (it is the
    switch current, p -> n): setOutPuts("SW1.I").

        branch equation:   V(p) - V(n) = (1 - s) * Roff * I
        s = 0.5 (1 + tanh((Vc - Vt) / Vw))        1 = closed, 0 = open

    s = 1 gives V = 0 (the 0 V source), s = 0 gives I = V/Roff, i.e. an open
    circuit as seen by the rest of the circuit (Roff is large).  The steep
    smooth transition of width Vw keeps Newton's method and the time step well
    behaved.

    Terminals: SwitchV(p, n, cp, cn)
    Parameters:
        Vt    threshold voltage (V)                         0.5
        Vw    width of the transition (V)                   1e-3
        Roff  resistance of the removed branch (ohm)        1e12
    Live simulation:  live() writes the state to the parameter `act` (1 = closed,
    i.e. Vc >= Vt) for the widgets of the symbol (Automatic switch).  It is only
    called by the Live simulation and does not change any other analysis.
    Because the closed switch is an ideal voltage source, do not put it in a loop
    of ideal voltage sources (and keep a resistance in series, as with any 0 V
    source).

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
   * - ``Roff``
     - ``1000000000000.0``
     - Ω
     - Resistance of the removed (open) branch
   * - ``act``
     - ``0.0``
     - –
     - State for the Live widgets: 1 = closed (written by live())
