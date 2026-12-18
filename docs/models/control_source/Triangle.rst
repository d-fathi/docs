Triangle
========

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Triangle

    X1 = Triangle("out")
    X1.setParams("A=1 F=1000")

Terminals
---------

``Triangle(out)``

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
     - Amplitude
   * - ``F``
     - 1000.0
     - Hz
     - Frequency (the period is 1/F)
   * - ``Ph``
     - 0.0
     - deg
     - Phase
   * - ``Off``
     - 0.0
     - V
     - Offset

The symbol of the application sets ``A=1 F=1000``.

Symbol
------

.. figure:: /_static/images/symbols/Triangle_symbol.svg
   :alt: Triangle symbol
   :align: center
   :width: 180px

   Triangle symbol as displayed in the PyAMS application.

Description
-----------

This class implements a triangle wave generator. The output is a voltage against the ground, with the amplitude ``A``, the frequency ``F``, the phase ``Ph`` and the offset ``Off``.

The phase in cycles is :math:`x = F\,t + Ph/360`, and the output is:

.. math::

   V_{out} = Off + A \cdot s(x)

where :math:`s(x)` is a triangle:

.. math::

   s(x) = \begin{cases} 4x - 1 & x < 0.5 \\ 3 - 4x & \text{otherwise} \end{cases}

**Attributes**

* ``V`` (signal): Output voltage.
* ``A`` (param): Amplitude in V, default 1.
* ``F`` (param): Frequency in Hz, default 1 kHz. The period is :math:`1/F`.
* ``Ph`` (param): Phase in degrees, default 0.
* ``Off`` (param): Offset in V, default 0.

**Methods**

* ``analog()``: Computes the phase at the present time, reduces it to the range 0 to 1 and adds :math:`Off + A\,s(x)` to the output.

The output starts at :math:`Off - A`, reaches :math:`Off + A` at half of the period and comes back.

Source Code
-----------

.. code-block:: python

    from math import sin, cos, tanh, pi
    from pyams.lib import signal, param, model, time
    from pyams.lib import voltage


    class _Wave(model):
        """
        Base of the periodic generators: one output, a voltage against the ground.

            phase = F * t + Ph/360          (in cycles)
            Vout  = Off + A * shape(phase)

        Terminal: Generator(out).

        Attributes:
            A   (param): amplitude, V (default 1).
            F   (param): frequency, Hz (default 1 kHz); the period is 1/F.
            Ph  (param): phase, degrees (default 0).
            Off (param): offset, V (default 0).
        """
        def __init__(self, out):
            self.V = signal('out', voltage, out, '0')

            self.A = param(1.0, 'V', 'Amplitude')
            self.F = param(1000.0, 'Hz', 'Frequency (the period is 1/F)')
            self.Ph = param(0.0, 'deg', 'Phase')
            self.Off = param(0.0, 'V', 'Offset')

        def _phase(self):
            """Phase in cycles, reduced to [0, 1)."""
            x = float(self.F) * float(time) + float(self.Ph) / 360.0
            return x - int(x // 1)

        def analog(self):
            self.V += self.Off + self.A * self.shape(self._phase())


    class Triangle(_Wave):
        """Triangle wave between Off-A and Off+A (starts at Off-A, peaks at half period)."""
        def shape(self, x):
            return 4.0 * x - 1.0 if x < 0.5 else 3.0 - 4.0 * x
