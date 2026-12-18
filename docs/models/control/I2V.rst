I2V
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import I2V

    X1 = I2V("p", "n", "out")
    X1.setParams("K=1")

Terminals
---------

``I2V(p, n, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``K``
     - 1.0
     - V/A
     - Conversion factor

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/I2V_symbol.svg
   :alt: I2V symbol
   :align: center
   :width: 293px

   I2V symbol as displayed in the PyAMS application.

Description
-----------

This class implements a current-to-voltage converter. It measures the current of a branch and gives it as a voltage against the ground:

.. math::

   V_{out} = K \, I

The measuring branch between ``p`` and ``n`` is an ideal ammeter, a source of 0 V. Connect it **in series** with the branch to measure. The current ``I`` enters at ``p`` and leaves at ``n``. The output is an ideal voltage source.

**Attributes**

* ``Vs`` (signal): The 0 V measuring branch between ``p`` and ``n``.
* ``I`` (signal): The current of the branch, from ``p`` to ``n``.
* ``Vout`` (signal): Output voltage, between ``out`` and ground.
* ``K`` (param): Conversion factor in V/A, default 1.

**Methods**

* ``analog()``: Sets the voltage of the measuring branch to 0 and adds :math:`K\,I` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage, current


    class I2V(model):
        """
        Current-to-voltage converter of a block diagram: it measures the current of
        a branch and gives it as a voltage against the ground:

            Vout = K * I

        The measuring branch (p, n) is an ideal ammeter (a zero-volt source), so
        connect it IN SERIES with the branch to measure; I is the current that
        enters at p and leaves at n.  The output is an ideal voltage source.

        Terminals: I2V(p, n, out).

        Attributes:
            Vs   (signal): the 0 V measuring branch between p and n.
            I    (signal): its current, from p to n.
            Vout (signal): output voltage, out to ground.
            K    (param): conversion factor, V/A (default 1).
        """
        def __init__(self, p, n, out):
            self.Vs = signal('out', voltage, p, n)         # zero-volt ammeter
            self.I = signal('in', current, p, n)
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, 'V/A', 'Conversion factor')

        def analog(self):
            self.Vs += 0.0
            self.Vout += self.K * self.I
