Relay
=====

.. code-block:: python

    from pyams.models import Relay

    X1 = Relay(cp, cn, com, no, nc=None)

.. code-block:: text

    Electromechanical relay: a coil (resistance Rc in series with inductance Lc)
    that moves the contacts when enough current flows through it.

        coil :  V(cp, cn) = Rc * I + Lc * dI/dt

        com ---o   o--- no          normally open contact   (closed when energized)
                \
                 o----- nc          normally closed contact (open when energized)

    Operation (with hysteresis and mechanical delay):
        the coil is "energized" when I rises above the pull-in current Ion and
        stays so until I falls below the drop-out current Ioff (Ioff < Ion);
        the contacts then move Ton seconds after the coil became energized and
        Toff seconds after it was released.  A change of the coil state that
        is reverted before the delay has elapsed is ignored (the armature does
        not move).  Contacts: resistance Ron when closed, Roff when open.

    Terminals: Relay(cp, cn, com, no, nc=None)
        cp, cn  coil terminals;  com  common contact;  no  normally open contact;
        nc      normally closed contact (optional: leave out for an SPST relay).
        The coil and the contacts are electrically isolated from each other.
    Parameters:
        Rc    coil resistance (ohm)                          70
        Lc    coil inductance (H)                            0.1
        Ion   pull-in current (A)                            0.05   (about 75 % of 5 V / Rc)
        Ioff  drop-out current (A)                           0.01
        Ton   operate time (s)                               5 ms
        Toff  release time (s)                               3 ms
        Ron   closed contact resistance (ohm)                0.05
        Roff  open contact resistance (ohm)                  1e9
    Signals / probes:  setOutPuts("K1.I") coil current,  "K1.pos" armature
    position (1 = energized position: no closed, nc open),  "K1.Ino", "K1.Inc"
    contact currents (com -> no, com -> nc).

    Live simulation:  live() writes the armature position to the parameter `act`
    (1 = energized), so that the widgets of the symbol (Automatic switch /
    Automatic transfer switch) can follow the contacts.  It is only called by the
    Live simulation and does not change the result of any other analysis.

    The coil current is an unknown of the circuit (like an inductor).  When a relay
    coil is switched by a transistor, add a freewheeling diode across the coil,
    as in a real circuit, because the inductive current cannot stop at once.

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Rc``
     - ``70.0``
     - Ω
     - Coil resistance
   * - ``Lc``
     - ``0.1``
     - H
     - Coil inductance
   * - ``Ion``
     - ``0.05``
     - A
     - Pull-in current
   * - ``Ioff``
     - ``0.01``
     - A
     - Drop-out current
   * - ``Ton``
     - ``0.005``
     - s
     - Operate time
   * - ``Toff``
     - ``0.003``
     - s
     - Release time
   * - ``Ron``
     - ``0.05``
     - Ω
     - Closed contact resistance
   * - ``Roff``
     - ``1000000000.0``
     - Ω
     - Open contact resistance
   * - ``act``
     - ``0.0``
     - –
     - State for the Live widgets: 1 = energized (written by live())
