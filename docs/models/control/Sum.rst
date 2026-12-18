Sum
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Sum

    X1 = Sum("a", "b", "out")

Terminals
---------

``Sum(a, b, out)``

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

Symbol
------

.. figure:: /_static/images/symbols/Sum_symbol.svg
   :alt: Sum symbol
   :align: center
   :width: 189px

   Sum symbol as displayed in the PyAMS application.

Description
-----------

This class implements a summing junction with two inputs, drawn as a circle with a plus sign:

.. math::

   V_{out} = K_a V_a + K_b V_b

With :math:`K_a = 1` and :math:`K_b = -1` it is a subtractor, which gives the error of a feedback loop. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Va`` and ``Vb`` (signal): Input voltages ``a`` and ``b``.
* ``Vout`` (signal): Output voltage.
* ``Ka`` and ``Kb`` (param): Weight (sign) of each input in V/V, default 1. They can be negative.

**Methods**

* ``analog()``: Adds :math:`K_a V_a + K_b V_b` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Sum(model):
        """
        Summing junction of a block diagram with two inputs, in volts:

            Vout = Ka * Va + Kb * Vb

        The inputs draw no current; the output is an ideal voltage source (against
        the ground).  With Ka = 1 and Kb = -1 it is a subtractor (the error of a
        feedback loop).

        Terminals: Sum(a, b, out).

        Attributes:
            Va, Vb (signal): input voltages, a and b to ground (no current).
            Vout   (signal): output voltage, out to ground.
            Ka, Kb (param): sign / weight of each input, V/V (default 1).
        """
        def __init__(self, a, b, out):
            self.Va = signal('in', voltage, a, '0')
            self.Vb = signal('in', voltage, b, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.Ka = param(1.0, 'V/V', 'Weight of input a')
            self.Kb = param(1.0, 'V/V', 'Weight of input b')

        def analog(self):
            self.Vout += self.Ka * self.Va + self.Kb * self.Vb
