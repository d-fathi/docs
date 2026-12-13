Switch SPST
===========

.. note::

   This model is in the library of the PyAMS software 0.9.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import SwitchSPST

    SW1 = SwitchSPST("p", "n")
    SW1.setParams("state=0")

Terminals
---------

``SwitchSPST(p, n)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``state``
     - 0.0
     - –
     - Position: 1 = closed, 0 = open
   * - ``Ron``
     - 0.001
     - Ω
     - Closed resistance
   * - ``Roff``
     - 1000000000.0
     - Ω
     - Open resistance

The symbol of the application sets ``state=0``.

Symbol
------

.. figure:: /_static/images/symbols/SwitchSPST_symbol.svg
   :alt: Switch SPST symbol
   :align: center
   :width: 306px

   Switch SPST symbol as displayed in the PyAMS application.

Description
-----------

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

Source Code
-----------

.. code-block:: python

    from pyams.lib import model, signal, param, voltage, current


    class SwitchSPST(model):
        """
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
        """
        def __init__(self, p, n):
            self.V = signal('in', voltage, p, n)
            self.I = signal('out', current, p, n)
            self.state = param(0.0, '', 'Position: 1 = closed, 0 = open')
            self.Ron = param(1e-3, 'Ω', 'Closed resistance')
            self.Roff = param(1e9, 'Ω', 'Open resistance')

        def analog(self):
            self.I += self.V / (self.Ron if self.state >= 0.5 else self.Roff)
