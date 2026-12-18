Max
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Max

    X1 = Max("a", "b", "out")

Terminals
---------

``Max(a, b, out)``

Parameters
----------

This model has no parameters.

Symbol
------

.. figure:: /_static/images/symbols/Max_symbol.svg
   :alt: Max symbol
   :align: center
   :width: 219px

   Max symbol as displayed in the PyAMS application.

Description
-----------

This class implements a block that gives the larger of its two inputs:

.. math::

   V_{out} = \max(V_a, V_b)

In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Va`` and ``Vb`` (signal): Input voltages ``a`` and ``b``.
* ``Vout`` (signal): Output voltage.

**Methods**

* ``analog()``: Adds the maximum of the two inputs to the output.

This block has no parameter. With one input held at a constant it is a one-sided limiter.

Source Code
-----------

.. code-block:: python

    from math import tanh
    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Max(model):
        """
        Maximum of two inputs, in volts:  Vout = max(Va, Vb)

        Terminals: Max(a, b, out).
        """
        def __init__(self, a, b, out):
            self.Va = signal('in', voltage, a, '0')
            self.Vb = signal('in', voltage, b, '0')
            self.Vout = signal('out', voltage, out, '0')

        def analog(self):
            self.Vout += max(float(self.Va), float(self.Vb))
