DiodeBridge
===========

.. code-block:: python

    from pyams.models import DiodeBridge

    X1 = DiodeBridge(ac1, ac2, plus, minus)

.. code-block:: text

    Full-wave diode bridge rectifier built from four Diode sub-models
    (described in subcircuit()).

    Terminals:
        ac1, ac2 : AC input terminals.
        plus     : positive DC output.
        minus    : negative DC output.

    Parameters (shared by the four diodes):
        Iss (param): Saturation current (default: 1.0e-15 A).
        Vt  (param): Thermal voltage (default: 0.025 V).
        n   (param): Ideality factor (default: 1).

    Sub-models: D1 (ac1->plus), D2 (ac2->plus), D3 (minus->ac1), D4 (minus->ac2).
    Their currents can be recorded, e.g. setOutPuts("B1.D1.I").
    Output voltage: V(plus,minus) = |V(ac1,ac2)| - 2*Vd.

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Iss``
     - ``1e-15``
     - A
     - Saturation current
   * - ``Vt``
     - ``0.025``
     - V
     - Thermal voltage
   * - ``n``
     - ``1``
     - –
     - The ideality factor
