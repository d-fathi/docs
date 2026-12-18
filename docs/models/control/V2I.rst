V2I
===

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import V2I

    X1 = V2I("inp", "p", "n")
    X1.setParams("K=1")

Terminals
---------

``V2I(inp, p, n)``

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
     - A/V
     - Conversion factor

The symbol of the application sets ``K=1``.

Symbol
------

.. figure:: /_static/images/symbols/V2I_symbol.svg
   :alt: V2I symbol
   :align: center
   :width: 293px

   V2I symbol as displayed in the PyAMS application.

Description
-----------

This class implements a voltage-to-current converter. The input voltage, measured against the ground and drawing no current, sets the current of a source:

.. math::

   I = K \, V_{in}

The current flows through the source from ``p`` to ``n``: it is taken from the node ``p`` and delivered to the node ``n``.

**Attributes**

* ``Vin`` (signal): Input voltage, between ``inp`` and ground.
* ``I`` (signal): Output current, from ``p`` to ``n``.
* ``K`` (param): Conversion factor in A/V, default 1.

**Methods**

* ``analog()``: Adds :math:`K\,V_{in}` to the current.

Source Code
-----------

.. code-block:: python

    from pyams.lib import signal, param, model
    from pyams.lib import voltage, current


    class V2I(model):
        """
        Voltage-to-current converter of a block diagram: the input voltage
        (against the ground, no current drawn) sets the current of a source:

            I = K * Vin

        The current flows through the source from p to n: it is taken from the
        node p and delivered to the node n.

        Terminals: V2I(inp, p, n).

        Attributes:
            Vin (signal): input voltage, inp to ground.
            I   (signal): output current, from p to n.
            K   (param): conversion factor, A/V (default 1).
        """
        def __init__(self, inp, p, n):
            self.Vin = signal('in', voltage, inp, '0')
            self.I = signal('out', current, p, n)

            self.K = param(1.0, 'A/V', 'Conversion factor')

        def analog(self):
            self.I += self.K * self.Vin
