Constant
========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Constant

    X1 = Constant("out")
    X1.setParams("Value=1")

Terminals
---------

``Constant(out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``Value``
     - 1.0
     - V
     - Value

The symbol of the application sets ``Value=1``.

Symbol
------

.. figure:: /_static/images/symbols/Constant_symbol.svg
   :alt: Constant symbol
   :align: center
   :width: 180px

   Constant symbol as displayed in the PyAMS application.

Description
-----------

This class implements a constant generator:

.. math::

   V_{out} = V

The output is a voltage source against the ground.

**Attributes**

* ``V`` (signal): Output voltage.
* ``Value`` (param): The value in V, default 1.

**Methods**

* ``analog()``: Adds ``Value`` to the output.

It gives a reference or a set point in a block diagram.

Source Code
-----------

.. code-block:: python

    from math import sin, cos, tanh, pi
    from pyams.lib import signal, param, model, time
    from pyams.lib import voltage


    class Constant(model):
        """
        Constant generator:  Vout = V

        Terminal: Constant(out).

        Attributes:
            Value (param): value, V (default 1).
        """
        def __init__(self, out):
            self.V = signal('out', voltage, out, '0')
            self.Value = param(1.0, 'V', 'Value')

        def analog(self):
            self.V += self.Value
