Mul3
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Mul3

    X1 = Mul3("a", "b", "c", "out")

Terminals
---------

``Mul3(a, b, c, out)``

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
     - 1/V^2
     - Scale factor

Symbol
------

.. figure:: /_static/images/symbols/Mul3_symbol.svg
   :alt: Mul3 symbol
   :align: center
   :width: 189px

   Mul3 symbol as displayed in the PyAMS application.

Description
-----------

This class implements a multiplier with three inputs:

.. math::

   V_{out} = K \, V_a V_b V_c

In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Va``, ``Vb`` and ``Vc`` (signal): Input voltages.
* ``Vout`` (signal): Output voltage.
* ``K`` (param): Scale factor in 1/V\ :sup:`2`, default 1.

**Methods**

* ``analog()``: Adds :math:`K\,V_a V_b V_c` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Mul3(model):
        """
        Multiplier of a block diagram with three inputs, in volts:

            Vout = K * Va * Vb * Vc

        Terminals: Mul3(a, b, c, out).

        Attributes:
            Va, Vb, Vc (signal): input voltages, to ground (no current).
            Vout       (signal): output voltage, out to ground.
            K          (param): scale factor, 1/V^2 (default 1).
        """
        def __init__(self, a, b, c, out):
            self.Va = signal('in', voltage, a, '0')
            self.Vb = signal('in', voltage, b, '0')
            self.Vc = signal('in', voltage, c, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, '1/V^2', 'Scale factor')

        def analog(self):
            self.Vout += self.K * self.Va * self.Vb * self.Vc
