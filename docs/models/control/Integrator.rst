Integrator
==========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Integrator

    X1 = Integrator("inp", "out")
    X1.setParams("K=1")

Terminals
---------

``Integrator(inp, out)``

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
     - 1/s
     - Integration gain
   * - ``Ic``
     - 0.0
     - V
     - Initial output voltage

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/Integrator_symbol.svg
   :alt: Integrator symbol
   :align: center
   :width: 204px

   Integrator symbol as displayed in the PyAMS application.

Description
-----------

This class implements the ideal integrator block of a block diagram:

.. math::

   V_{out}(t) = I_c + K \int_0^t V_{in}\, dt

The integral starts at the beginning of the run. In a DC analysis, and at the start of a transient run, the output is the initial value ``Ic``. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``K`` (param): Integration gain in 1/s, default 1.
* ``Ic`` (param): Initial output voltage in V, default 0.

**Methods**

* ``analog()``: Adds ``idt(K * Vin, Ic)`` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage
    from pyams.lib import idt


    class Integrator(model):
        """
        Ideal integrator block of a block diagram, in volts:

            Vout(t) = Ic + K * integral of Vin dt        (from the start of the run)

        The input draws no current; the output is an ideal voltage source (against
        the ground).  In a DC analysis, and at the start of a transient run, the
        output is the initial value Ic.

        Terminals: Integrator(inp, out).

        Attributes:
            Vin  (signal): input voltage, inp to ground (no current).
            Vout (signal): output voltage, out to ground.
            K  (param): integration gain, 1/s (default 1).
            Ic (param): initial output voltage, V (default 0).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, '1/s', 'Integration gain')
            self.Ic = param(0.0, 'V', 'Initial output voltage')

        def analog(self):
            self.Vout += idt(self.K * self.Vin, self.Ic)
