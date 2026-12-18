Gain
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Gain

    X1 = Gain("inp", "out")
    X1.setParams("K=1")

Terminals
---------

``Gain(inp, out)``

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
     - V/V
     - Gain

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/Gain_symbol.svg
   :alt: Gain symbol
   :align: center
   :width: 189px

   Gain symbol as displayed in the PyAMS application.

Description
-----------

This class implements the gain block of a block diagram. The output is the input multiplied by a constant:

.. math::

   V_{out} = K \, V_{in}

A negative ``K`` gives an inverting block. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage, between ``inp`` and ground.
* ``Vout`` (signal): Output voltage, between ``out`` and ground.
* ``K`` (param): Gain in V/V, default 1.

**Methods**

* ``analog()``: Adds :math:`K \, V_{in}` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Gain(model):
        """
        Ideal gain block of a block diagram, in volts:

            Vout = K * Vin

        The input draws no current; the output is an ideal voltage source (against
        the ground), so its current is set by the circuit that it drives.
        A negative K gives an inverting block.

        Terminals: Gain(inp, out).

        Attributes:
            Vin  (signal): input voltage, inp to ground (no current).
            Vout (signal): output voltage, out to ground.
            K (param): gain, V/V (default 1).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, 'V/V', 'Gain')

        def analog(self):
            self.Vout += self.K * self.Vin
