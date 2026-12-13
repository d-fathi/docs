Live simulation
===============

The live simulation runs the circuit with Python **while you operate it**. Switches, push buttons, sliders and
knobs change parameters of the models as the simulation runs; LEDs, displays, gauges and scopes show the results.

Starting it
-----------

Open the **Live Simulation** panel (toolbar button *Live (interactive) simulation panel*). It has the controls:

* **Start / Stop**, **Pause** and **Reset**;
* **Step**, the simulated time of one step;
* **Speed**, the relation to real time.

Step and Speed are saved in the circuit file.

Live widgets
------------

A live widget is a drawing in the :doc:`symbol editor <symbols>` that is bound to a parameter, a signal or a pin of the model.
The widget tool of the symbol editor offers these types (the type is chosen in the properties):

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Kind
     - Types
   * - **Inputs** (you act on them)
     - Switch, push button, SPST and SPDT switch, push switch, slider, rotary knob.
   * - **Outputs** (they show a result)
     - LED, 7-segment display, polygon segment, gauge, bar, value display.
   * - **Automatic**
     - Automatic switch and automatic transfer switch, which follow the contacts of a relay.

A model can contain an optional method ``live(self)``, called after every accepted step, that writes output parameters
for the widgets. For example the ``LED`` model writes its brightness ``lit``, and the ``Relay`` model writes the position
of its armature ``act``:

.. code-block:: python

    class LED(model):
        ...
        def live(self):
            self.lit = min(1.0, max(0.0, self.I / self.Iref))

``live()`` is called only by the live simulation and does not change the result of any other analysis.

Live scope
----------

The **Live scope** tool places an oscilloscope in the schematic. It plots the signals of the circuit while
the simulation runs.

Probes
------

Probes show the changing value of their signal in the live simulation (``R1.I=2.1mA``; a digital signal shows 0 or 1).
The signals of the probes are added to the outputs of the live session, and when the simulation stops the probe returns to its
previous text.

Demos
-----

The folder ``demo/live`` has ready examples: *Live Demo*, *Relay Circuit*, *Logic Gates with Switches and LEDs*,
*RC Charge Discharge SPDT*, *RC Charge Discharge SPST*, *Chua's BJT* and *Resistor divider*. See :doc:`demos`.
