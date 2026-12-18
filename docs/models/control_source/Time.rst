Time
====

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Time

    X1 = Time("out")
    X1.setParams("K=1")

Terminals
---------

``Time(out)``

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
     - V/s
     - Scale factor

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/Time_symbol.svg
   :alt: Time symbol
   :align: center
   :width: 180px

   Time symbol as displayed in the PyAMS application.

Description
-----------

This class implements a time generator. The output is the simulation time, multiplied by a factor:

.. math::

   V_{out} = K \, t

The output is a voltage source against the ground.

**Attributes**

* ``V`` (signal): Output voltage.
* ``K`` (param): Scale factor in V/s, default 1.

**Methods**

* ``analog()``: Adds :math:`K\,t` to the output.

It is the time axis as a signal. With a nonlinear block it gives a function of time, such as :math:`\sin(t)`.

Source Code
-----------

.. code-block:: python

    from math import sin, cos, tanh, pi
    from pyams.lib import signal, param, model, time
    from pyams.lib import voltage


    class Time(model):
        """
        Time generator: the output is the simulation time,  Vout = K * t.

        Terminal: Time(out).

        Attributes:
            K (param): scale factor, V/s (default 1).
        """
        def __init__(self, out):
            self.V = signal('out', voltage, out, '0')
            self.K = param(1.0, 'V/s', 'Scale factor')

        def analog(self):
            self.V += self.K * float(time)
