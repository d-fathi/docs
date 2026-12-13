SwitchSPDT
==========

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.

.. code-block:: python

    from pyams.models import SwitchSPDT

    X1 = SwitchSPDT(com, no, nc)

.. code-block:: text

    Manual single pole, double throw (changeover) switch: the common terminal com
    is joined to one of two terminals, no or nc.

              o---- no
        com --o
              o---- nc

    The position is the parameter `pos`: com is joined to no (resistance Ron) and
    disconnected from nc (Roff) when pos >= 0.5, the other way round otherwise
    (pos = 0, the rest position).  It is set in the parameters of the part, and
    in the Live simulation it is changed while the circuit runs by the SPDT
    switch widget of the symbol (parameter `pos`, upper position = no).

    Terminals: SwitchSPDT(com, no, nc)
    Parameters:
        pos    position: 1 = com-no, 0 = com-nc              0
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
   * - ``pos``
     - ``0.0``
     - –
     - Position: 1 = com-no, 0 = com-nc
   * - ``Ron``
     - ``0.001``
     - Ω
     - Closed resistance
   * - ``Roff``
     - ``1000000000.0``
     - Ω
     - Open resistance
