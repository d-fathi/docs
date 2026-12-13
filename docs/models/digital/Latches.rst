Latches
=======

SRLatch
-------

.. code-block:: python

    from pyams.models import SRLatch

    X1 = SRLatch(s, r, q, qn)

.. code-block:: text

    SR latch (NOR type, active-high inputs).
        S = 1, R = 0 -> Q = 1      S = 0, R = 1 -> Q = 0
        S = 0, R = 0 -> holds      S = 1, R = 1 -> Q = Qn = 0 (forbidden state)

    Terminals: SRLatch(s, r, q, qn)       Parameter Ic: initial Q (0 or 1).

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ic``
     - ``0.0``
     - –
     - Initial Q

DLatch
------

.. code-block:: python

    from pyams.models import DLatch

    X1 = DLatch(d, en, q, qn)

.. code-block:: text

    D latch: transparent (Q follows D) while En = 1, holds while En = 0.

    Terminals: DLatch(d, en, q, qn)       Parameter Ic: initial Q.

Parameters
^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Ic``
     - ``0.0``
     - –
     - Initial Q
