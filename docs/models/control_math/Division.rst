Division
========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Division

    X1 = Division("a", "b", "out")
    X1.setParams("K=1")

Terminals
---------

``Division(a, b, out)``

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
     - V
     - Scale factor

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/Division_symbol.svg
   :alt: Division symbol
   :align: center
   :width: 189px

   Division symbol as displayed in the PyAMS application.

Description
-----------

This class implements a divider with two inputs. ``a`` is the numerator and ``b`` the denominator:

.. math::

   V_{out} = K \, \frac{V_a}{V_b}

The denominator is kept away from zero: if :math:`|V_b| < 10^{-12}` it is replaced by :math:`\pm 10^{-12}`, with the sign of :math:`V_b`. In a block diagram every signal is a voltage. The input draws no current and the output is an ideal voltage source against the ground, so the current of the output is set by the circuit it drives.

**Attributes**

* ``Va`` and ``Vb`` (signal): Numerator and denominator.
* ``Vout`` (signal): Output voltage.
* ``K`` (param): Scale factor in V, default 1.

**Methods**

* ``analog()``: Adds :math:`K\,V_a / V_b` to the output.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage


    class Division(model):
        """
        Divider block with two inputs, in volts:

            Vout = K * Va / Vb

        The denominator is kept away from zero (|Vb| >= 1e-12).

        Terminals: Division(a, b, out).  a is the numerator, b the denominator.

        Attributes:
            K (param): scale factor, V (default 1).
        """
        def __init__(self, a, b, out):
            self.Va = signal('in', voltage, a, '0')
            self.Vb = signal('in', voltage, b, '0')
            self.Vout = signal('out', voltage, out, '0')

            self.K = param(1.0, 'V', 'Scale factor')

        def analog(self):
            b = float(self.Vb)
            if abs(b) < 1e-12:
                b = 1e-12 if b >= 0 else -1e-12
            self.Vout += self.K * float(self.Va) / b
