Sum3
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Sum3

    X1 = Sum3("a", "b", "c", "out")

Terminals
---------

``Sum3(a, b, c, out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ka``
     - 1.0
     - V/V
     - Weight of input a
   * - ``Kb``
     - 1.0
     - V/V
     - Weight of input b
   * - ``Kc``
     - 1.0
     - V/V
     - Weight of input c

Symbol
------

.. figure:: /_static/images/symbols/Sum3_symbol.svg
   :alt: Sum3 symbol
   :align: center
   :width: 189px

   Sum3 symbol as displayed in the PyAMS application.

Description
-----------

This class implements a summing junction with three inputs. It is the same as :doc:`Sum` with a third input ``c``:

.. math::

   V_{out} = K_a V_a + K_b V_b + K_c V_c

In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Va``, ``Vb`` and ``Vc`` (signal): Input voltages.
* ``Vout`` (signal): Output voltage.
* ``Ka``, ``Kb`` and ``Kc`` (param): Weight (sign) of each input in V/V, default 1. They can be negative.

**Methods**

* ``analog()``: Adds :math:`K_a V_a + K_b V_b + K_c V_c` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Sum3(model):
        """
        Summing junction of a block diagram with three inputs, in volts:

            Vout = Ka * Va + Kb * Vb + Kc * Vc

        Same as Sum, with a third input c.

        Terminals: Sum3(a, b, c, out).

        Attributes:
            Va, Vb, Vc (signal): input voltages, to ground (no current).
            Vout       (signal): output voltage, out to ground.
            Ka, Kb, Kc (param): sign / weight of each input, V/V (default 1).
        """
        def __init__(self, a, b, c, out):
            self.Va = signal('in', voltage, a, '0')
            self.Vb = signal('in', voltage, b, '0')
            self.Vc = signal('in', voltage, c, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Ka = param(1.0, 'V/V', 'Weight of input a')
            self.Kb = param(1.0, 'V/V', 'Weight of input b')
            self.Kc = param(1.0, 'V/V', 'Weight of input c')

        def analog(self):
            self.Vout += self.Ka * self.Va + self.Kb * self.Vb + self.Kc * self.Vc
