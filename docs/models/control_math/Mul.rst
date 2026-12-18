Mul
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Mul

    X1 = Mul("a", "b", "out")

Terminals
---------

``Mul(a, b, out)``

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
     - 1/V
     - Scale factor

Symbol
------

.. figure:: /_static/images/symbols/Mul_symbol.svg
   :alt: Mul symbol
   :align: center
   :width: 189px

   Mul symbol as displayed in the PyAMS application.

Description
-----------

This class implements a multiplier with two inputs:

.. math::

   V_{out} = K \, V_a V_b

In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Va`` and ``Vb`` (signal): Input voltages ``a`` and ``b``.
* ``Vout`` (signal): Output voltage.
* ``K`` (param): Scale factor in 1/V, default 1.

**Methods**

* ``analog()``: Adds :math:`K\,V_a V_b` to the output.

With ``K`` = 1 and inputs in volts the result is in V\ :sup:`2`; use ``K`` to scale it back to volts (for example 0.1 for a 10 V full scale).

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Mul(model):
        """
        Multiplier of a block diagram with two inputs, in volts:

            Vout = K * Va * Vb

        The inputs draw no current; the output is an ideal voltage source (against
        the ground).

        Terminals: Mul(a, b, out).

        Attributes:
            Va, Vb (signal): input voltages, a and b to ground (no current).
            Vout   (signal): output voltage, out to ground.
            K      (param): scale factor, 1/V (default 1).
        """
        def __init__(self, a, b, out):
            self.Va = signal('in', voltage, a, '0')
            self.Vb = signal('in', voltage, b, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, '1/V', 'Scale factor')

        def analog(self):
            self.Vout += self.K * self.Va * self.Vb
