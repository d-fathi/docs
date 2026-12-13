SwitchSPST
==========

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.

.. code-block:: python

    from pyams.models import SwitchSPST

    X1 = SwitchSPST(p, n)

.. code-block:: text

    Manual single pole, single throw switch: one contact between p and n.

        p ----o   o---- n

    The position is the parameter `state`: closed (resistance Ron) when
    state >= 0.5, open (resistance Roff) otherwise.  It is set in the parameters
    of the part, and in the Live simulation it is changed while the circuit runs
    by the SPST switch widget of the symbol (parameter `state`).

    Terminals: SwitchSPST(p, n)
    Parameters:
        state  position: 1 = closed, 0 = open               0
        Ron    closed resistance (ohm)                      1e-3
        Roff   open resistance (ohm)                        1e9

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``state``
     - ``0.0``
     - –
     - Position: 1 = closed, 0 = open
   * - ``Ron``
     - ``0.001``
     - Ω
     - Closed resistance
   * - ``Roff``
     - ``1000000000.0``
     - Ω
     - Open resistance
