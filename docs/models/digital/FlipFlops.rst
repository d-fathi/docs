FlipFlops
=========

DFF
---

.. code-block:: python

    from pyams.models import DFF

    X1 = DFF(d, clk, q, qn=None, rst=None, set_=None)

.. code-block:: text

    Positive-edge D flip-flop: Q takes D on the rising edge of Clk (after Tpd).
    Optional asynchronous reset (rst) and set (set_) pins, active high, reset first.

    Terminals: DFF(d, clk, q, qn=None, rst=None, set_=None)
    Parameter Ic: initial Q (0 or 1).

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

JKFF
----

.. code-block:: python

    from pyams.models import JKFF

    X1 = JKFF(j, k, clk, q, qn=None, rst=None, set_=None)

.. code-block:: text

    Positive-edge JK flip-flop: on the rising edge of Clk
        J K = 00 hold, 01 reset, 10 set, 11 toggle,   i.e.  Q+ = J Q' + K' Q
    Optional asynchronous reset / set pins as in DFF.

    Terminals: JKFF(j, k, clk, q, qn=None, rst=None, set_=None)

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
