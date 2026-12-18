TF2
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import TF2

    X1 = TF2("inp", "out")
    X1.setParams("K=1 wn=1000 zeta=0.7")

Terminals
---------

``TF2(inp, out)``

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
     - DC gain
   * - ``wn``
     - 1000.0
     - rad/s
     - Natural pulsation
   * - ``zeta``
     - 0.7
     - –
     - Damping ratio

The symbol of the application sets ``K=1 wn=1000 zeta=0.7``.

Symbol
------

.. figure:: /_static/images/symbols/TF2_symbol.svg
   :alt: TF2 symbol
   :align: center
   :width: 324px

   TF2 symbol as displayed in the PyAMS application.

Description
-----------

This class implements a second-order transfer function:

.. math::

   \frac{V_{out}}{V_{in}} = \frac{K\,\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}

``wn`` is the natural pulsation and ``zeta`` the damping ratio. With :math:`\zeta < 1` the step response oscillates, with :math:`\zeta = 1` it is critically damped, and with :math:`\zeta > 1` it is slower and does not overshoot. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Vin`` (signal): Input voltage.
* ``Vout`` (signal): Output voltage.
* ``K`` (param): DC gain in V/V, default 1.
* ``wn`` (param): Natural pulsation in rad/s, default 1000.
* ``zeta`` (param): Damping ratio, default 0.7.

**Methods**

* ``analog()``: Writes the equation as two integrals, with :math:`v` the derivative of the output:

  .. math::

     V_{out} = \int v\, dt, \qquad v = \int \left( K\omega_n^2 V_{in} - 2\zeta\omega_n v - \omega_n^2 V_{out} \right) dt

**Notes**

The block uses one hidden node, named after the output node plus ``__v``, for the derivative of the output. Take a simulation step much smaller than :math:`1/\omega_n`.

Source Code
-----------

.. code-block:: python

    from math import sqrt
    from pyams.lib import signal, param, model, idt
    from pyams.lib import voltage


    class TF2(model):
        """
        Transfer function of the second order, in volts:

            Vout / Vin = K * wn^2 / (s^2 + 2*zeta*wn*s + wn^2)

        The input draws no current; the output is an ideal voltage source.  The
        block uses one hidden node (named after the output node plus "__v") for
        the derivative of the output.  Take a simulation step much smaller than
        1/wn.

        Terminals: TF2(inp, out).

        Attributes:
            K    (param): DC gain, V/V (default 1).
            wn   (param): natural pulsation, rad/s (default 1000).
            zeta (param): damping ratio (default 0.7).
        """
        def __init__(self, inp, out):
            self.Vin = signal('in', voltage, inp, '0')
            self.Vout = signal('out', voltage, out, '0')
            self.Vy = signal('in', voltage, out, '0')
            inner = '%s__v' % out
            self.Vdo = signal('out', voltage, inner, '0')  # state: derivative of the output
            self.Vd = signal('in', voltage, inner, '0')

            self.K = param(1.0, 'V/V', 'DC gain')
            self.wn = param(1000.0, 'rad/s', 'Natural pulsation')
            self.zeta = param(0.7, '', 'Damping ratio')

        def analog(self):
            w = self.wn
            self.Vout += idt(self.Vd, 0.0)
            self.Vdo += idt(self.K * w * w * self.Vin
                            - 2.0 * self.zeta * w * self.Vd - w * w * self.Vy, 0.0)
