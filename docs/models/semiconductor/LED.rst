LED
===

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.

.. code-block:: python

    from pyams.models import LED

    X1 = LED(a, k)

.. code-block:: text

    Light emitting diode: a diode (Shockley equation) given by its forward
    voltage Vf at the current If, plus the parameter `lit` for the live
    polygon of the symbol.

        a (anode) ---|>|--- k (cathode)

    The LED needs a series resistor (a diode alone has no current limit).

    Terminals: LED(a, k)
    Parameters:
        Vf    forward voltage at the current If (V)         1.9  (red)
        If    current at which the forward voltage is Vf    10e-3
        n     ideality factor                               2
        Vt    thermal voltage (V)                           0.025
        Iref  current of a fully lit LED (A)                5e-3
        lit   brightness 0 ... 1 = I / Iref, written by live() for the live
              polygon of the symbol (it lights up when lit >= 0.5)

    Typical Vf: red 1.9 V, yellow 2.1 V, green 2.2 V, blue 3.0 V
    (the symbols LED Red, LED Yellow, LED Green and LED Blue set it).

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Vf``
     - ``1.9``
     - V
     - Forward voltage at the current If
   * - ``If``
     - ``0.01``
     - A
     - Current at which the forward voltage is Vf
   * - ``n``
     - ``2.0``
     - –
     - Ideality factor
   * - ``Vt``
     - ``0.025``
     - V
     - Thermal voltage
   * - ``Iref``
     - ``0.005``
     - A
     - Current of a fully lit LED
   * - ``lit``
     - ``0.0``
     - –
     - Brightness 0 ... 1 (output for the live polygon)
