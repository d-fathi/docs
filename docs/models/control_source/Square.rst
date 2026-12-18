Square
======

.. note::

   This model is in the library of the PyAMS software 1.0.0. It is not in ``pyams-lib`` 0.8.1 on PyPI yet.


.. code-block:: python

    from pyams.models import Square

    X1 = Square("out")
    X1.setParams("A=1 F=1000")

Terminals
---------

``Square(out)``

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
   * - ``Duty``
     - 0.5
     - –
     - High fraction of the period

The symbol of the application sets ``A=1 F=1000``.

Symbol
------

.. figure:: /_static/images/symbols/Square_symbol.svg
   :alt: Square symbol
   :align: center
   :width: 180px

   Square symbol as displayed in the PyAMS application.

Description
-----------

This class implements a square wave generator. The output is a voltage against the ground, with the amplitude ``A``, the frequency ``F``, the phase ``Ph`` and the offset ``Off``.

The phase in cycles is :math:`x = F\,t + Ph/360`, and the output is:

.. math::

   V_{out} = Off + A \cdot s(x)

where :math:`s(x)` is high for the first part of each period, then low:

.. math::

   s(x) = \begin{cases} +1 & x < Duty \\ -1 & \text{otherwise} \end{cases}

**Attributes**

* ``V`` (signal): Output voltage.
* ``A`` (param): Amplitude in V, default 1.
* ``F`` (param): Frequency in Hz, default 1 kHz. The period is :math:`1/F`.
* ``Ph`` (param): Phase in degrees, default 0.
* ``Duty`` (param): Fraction of the period at the high level, from 0 to 1, default 0.5.
* ``Off`` (param): Offset in V, default 0.

**Methods**

* ``analog()``: Computes the phase at the present time, reduces it to the range 0 to 1 and adds :math:`Off + A\,s(x)` to the output.

The output is between :math:`Off - A` and :math:`Off + A`. It is high for the first ``Duty`` part of the period.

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


    class Square(_Wave):
        """
        Square wave between Off-A and Off+A (high for the first Duty of the cycle).

        Extra attribute: Duty (param), the high fraction of the period, 0..1
        (default 0.5).
        """
        def __init__(self, out):
            super().__init__(out)
            self.Duty = param(0.5, '', 'High fraction of the period')

        def shape(self, x):
            return 1.0 if x < self.Duty else -1.0
