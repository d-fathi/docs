Models
======

PyAMS ships more than 90 ready-made models. Every model is a class of ``pyams.models``; it is created with the names of the nodes its terminals are connected to, and its parameters are set with ``setParams()``.

.. code-block:: python

    from pyams.models import Resistor, DCVoltage, Diode

    R1 = Resistor("In", "Out")     # terminals p, n
    R1.setParams("R=4.7KΩ")
    print(R1.getParams())

``help(Resistor)`` prints the documentation of a model, including its equations.

Every page of this section has the same parts: the way to create the model, its terminals, its parameters, its symbol in the PyAMS software, a description and the source code. The groups and the elements are in the order of the symbols library of the PyAMS software. The Control groups are the blocks of block diagrams (gain, integrator, PID, transfer functions, mathematical functions and sources), all in volts.

.. toctree::
   :maxdepth: 2

   basic/index
   sources/index
   semiconductor/index
   ics/index
   mixed/index
   digital/index
   control/index
   control_math/index
   control_source/index
   other/index
