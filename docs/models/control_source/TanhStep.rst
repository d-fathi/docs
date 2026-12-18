TanhStep
========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import TanhStep

    X1 = TanhStep("out")
    X1.setParams("A=1")

Terminals
---------

``TanhStep(out)``

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 18 46

   * - Name
     - Default
     - Unit
     - Description
   * - ``A``
     - 1.0
     - V
     - Half of the swing
   * - ``Td``
     - 0.001
     - s
     - Time of the middle of the step
   * - ``Tau``
     - 0.0001
     - s
     - Time constant of the transition
   * - ``Off``
     - 0.0
     - V
     - Offset

The symbol of the application sets ``A=1``.

Symbol
------

.. figure:: /_static/images/symbols/TanhStep_symbol.svg
   :alt: TanhStep symbol
   :align: center
   :width: 180px

   TanhStep symbol as displayed in the PyAMS application.

Description
-----------

This class implements a smooth step, a hyperbolic tangent:

.. math::

   V_{out} = Off + A \tanh\!\left(\frac{t - T_d}{\tau}\right)

It goes from :math:`Off - A` to :math:`Off + A` around the time :math:`T_d`. The transition lasts a few ``Tau``. It is an alternative to :doc:`Step` that has no corner, which is easier for the solver and for blocks such as the derivative. The output is a voltage source against the ground.

**Attributes**

* ``V`` (signal): Output voltage.
* ``A`` (param): Half of the swing in V, default 1.
* ``Td`` (param): Time of the middle of the step in s, default 1 ms.
* ``Tau`` (param): Time constant of the transition in s, default 0.1 ms.
* ``Off`` (param): Offset in V, default 0.

**Methods**

* ``analog()``: Adds the value of the formula above, at the present time, to the output.

Source Code
-----------

.. code-block:: python

    from math import sin, cos, tanh, pi
    from pyams.lib import signal, param, model, time
    from pyams.lib import voltage


    class TanhStep(model):
        """
        Smooth step (hyperbolic tangent):

            Vout = Off + A * tanh((t - Td) / Tau)

        It goes from Off-A to Off+A around t = Td; the transition lasts a few Tau.

        Terminal: TanhStep(out).

        Attributes:
            A   (param): half of the swing, V (default 1).
            Td  (param): time of the middle of the step, s (default 1 ms).
            Tau (param): time constant of the transition, s (default 0.1 ms).
            Off (param): offset, V (default 0).
        """
        def __init__(self, out):
            self.V = signal('out', voltage, out, '0')

            self.A = param(1.0, 'V', 'Half of the swing')
            self.Td = param(1e-3, 's', 'Time of the middle of the step')
            self.Tau = param(1e-4, 's', 'Time constant of the transition')
            self.Off = param(0.0, 'V', 'Offset')

        def analog(self):
            self.V += self.Off + self.A * tanh((float(time) - self.Td) / self.Tau)
