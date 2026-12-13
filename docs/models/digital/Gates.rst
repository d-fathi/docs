Gates
=====

NOT
---

.. code-block:: python

    from pyams.models import NOT

    X1 = NOT(a, y)

.. code-block:: text

    Inverter.  NOT(a, y).  Logic family and delay: see dsignal (Tpd = 10 ns).

AND
---

.. code-block:: python

    from pyams.models import AND

    X1 = AND(a, b, y)

.. code-block:: text

    2-input AND.  AND(a, b, y).

OR
--

.. code-block:: python

    from pyams.models import OR

    X1 = OR(a, b, y)

.. code-block:: text

    2-input OR.  OR(a, b, y).

NAND
----

.. code-block:: python

    from pyams.models import NAND

    X1 = NAND(a, b, y)

.. code-block:: text

    2-input NAND.  NAND(a, b, y).

NOR
---

.. code-block:: python

    from pyams.models import NOR

    X1 = NOR(a, b, y)

.. code-block:: text

    2-input NOR.  NOR(a, b, y).

XOR
---

.. code-block:: python

    from pyams.models import XOR

    X1 = XOR(a, b, y)

.. code-block:: text

    2-input XOR.  XOR(a, b, y).

XNOR
----

.. code-block:: python

    from pyams.models import XNOR

    X1 = XNOR(a, b, y)

.. code-block:: text

    2-input XNOR.  XNOR(a, b, y).
