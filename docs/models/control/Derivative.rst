Derivative
==========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Derivative

    X1 = Derivative("inp", "out")
    X1.setParams("K=1")

Terminals
---------

``Derivative(inp, out)``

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
     - s
     - Derivative time

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/Derivative_symbol.svg
   :alt: Derivative symbol
   :align: center
   :width: 219px

   Derivative symbol as displayed in the PyAMS application.

Description
-----------

This class implements the ideal derivative block of a block diagram:

.. math::

   V_{out} = K \, \frac{dV_{in}}{dt}

The derivative is 0 in a DC analysis and at the start of a transient run. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

An ideal derivative amplifies noise and steps. Drive it with a signal that has no jump, or keep ``K`` small.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``K`` (param): Derivative time in s, default 1.

**Methods**

* ``analog()``: Adds ``K * ddt(Vin)`` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage
    from pyams.lib import ddt


    class Derivative(model):
        """
        Ideal derivative block of a block diagram, in volts:

            Vout = K * dVin/dt

        The input draws no current; the output is an ideal voltage source (against
        the ground).  The derivative is 0 in a DC analysis and at the start of a
        transient run.  An ideal derivative amplifies noise and steps: drive it
        with a signal that has no jump, or keep K small.

        Terminals: Derivative(inp, out).

        Attributes:
            Vin  (signal): input voltage, inp to ground (no current).
            Vout (signal): output voltage, out to ground.
            K (param): derivative time, s (V.s/V, default 1).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, 's', 'Derivative time')

        def analog(self):
            self.Vout += self.K * ddt(self.Vin)
