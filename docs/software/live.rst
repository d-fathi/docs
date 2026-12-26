.. _live-simulation:

Live Simulation
===============

The **Live Simulation** panel runs the circuit *while you look at it*. Instead of
pressing *Run*, waiting for the analysis to end and reading a plot, the circuit is
solved step by step, in real time, and the results appear at once in the schematic:
oscilloscopes draw the curves, LEDs light, probes show their values and the current
moves along the wires. You can click switches, move sliders and even edit the circuit
while it runs.

.. figure:: img/run_rc.png
   :width: 100%
   :align: center

   An RC circuit in the live simulation. The SPDT switch was clicked: the capacitor
   charges and the scope draws its voltage while the simulation is running.

.. contents:: On this page
   :local:
   :depth: 2


Quick start
-----------

1. Open (or draw) a circuit. The demo circuits in the folder ``demo/live`` of the
   Start Page are made for the live simulation, for example *RC Charge Discharge SPDT*
   and *Logic Gates with Switches and LEDs*.
2. Open the **Live Simulation** panel (the *Live Simulation* icon of the toolbar, the one with the pulse).
3. Press **Run** (the triangle).
4. Click a switch, drag a slider, watch the scope.
5. **Pause** freezes the simulation, **Run** resumes it, **Reset** goes back to
   :math:`t = 0` and **Stop** ends the session.

.. figure:: img/panel_idle.png
   :align: center
   :width: 45%

   The panel before the first run.

The panel
---------

========================  ==========================================================================
Control                   What it does
========================  ==========================================================================
**Run**                   Starts the simulation, or resumes it after a Pause. It is green while the
                          simulation is running.
**Pause**                 Freezes the simulation (the circuit time and the state of every element are
                          kept). The button is orange while the simulation is paused.
**Stop**                  Ends the session. The schematic returns to its normal look.
**Reset**                 Starts again from :math:`t = 0` with the same circuit; the scopes are cleared.
**Live**                  Switch for the automatic re-run when a control changes.
**Current flow**          Shows moving dots on the wires and pins (see :ref:`live-current`).
**Step**                  The fixed time step of the circuit (default ``1ms``). Use a step much smaller
                          than the fastest time constant of the circuit.
**Speed**                 Circuit seconds per real second: *Real time*, *x 0.1*, *x 0.01*, *x 0.001* or
                          *Max* (as fast as the computer can go).
**Widgets**               The list of the widgets of the circuit with their current value (inputs
                          marked with a right arrow, outputs with a left arrow).
========================  ==========================================================================

The line below the controls shows the circuit time and the achieved speed, for example
``t = 1.94 s 1.0x``. If Python cannot keep up with the speed you asked for, ``(too slow)``
is added: increase the *Step*, or choose a lower *Speed*.

The *Step*, *Speed* and *Current flow* options are saved with the circuit file, so they
are restored the next time the file is opened.

.. figure:: img/run_paused.png
   :width: 100%
   :align: center

   Pause: the curves and the values stay where they are, and the Pause button is
   orange. Run continues from the same instant.


How it works
------------

The live simulation is not an animation of a finished result. The schematic and a
Python process talk to each other all the time:

.. figure:: img/arch.png
   :width: 100%
   :align: center

   The two sides of the live simulation.

1. **Start.** When you press *Run*, PyAMS generates the Python code of the circuit from the
   schematic (the same code you see with *PyAMS Circuit > show*) and starts a Python process
   (``liveSession.py``). It sends the code together with the settings: the step, the speed,
   the signals to follow (the channels of the scopes, the probes, the widgets bound to the
   model) and whether the current flow is wanted.
2. **A step at a time.** In the process, the class ``LiveRunner`` of the module
   ``pyams.live`` solves *one* time step of the circuit with the normal PyAMS solver
   (Newton iterations with implicit integration), then waits until the real clock catches
   up with the circuit time multiplied by the speed. The state of the elements (the charge of
   a capacitor, the current of an inductor) is kept from one step to the next, so the simulation
   can be paused and continued at any moment.
3. **Events.** About every 40 ms of real time the process sends the new samples to the
   window: the voltages and currents for the scopes and probes, the values of the output widgets
   and, if wanted, the currents of the pins. The window draws them as they arrive.
4. **Commands.** In the other direction the window sends what the user does: a click on a switch
   or a movement of a slider becomes an *input* command, which changes the value of a parameter of
   the model before the next step. *Pause*, *Resume*, *Reset*, *Stop* and the speed are commands too.

The messages are small JSON objects, one per line, on the standard input and output of the Python
process. The commands and events are:

.. list-table:: Commands (window to Python)
   :header-rows: 1
   :widths: 22 78

   * - Command
     - Meaning
   * - ``input``
     - a widget (switch, slider...) changed: the bound parameter takes the new value
   * - ``pause`` / ``resume``
     - freeze and continue
   * - ``reset``
     - start again from :math:`t = 0`
   * - ``stop``
     - end the session
   * - ``rate``
     - new speed
   * - ``currents``
     - switch the pin currents on or off
   * - ``setparams``
     - new parameters of an element, typed in the drawing (see :ref:`live-editing`)

.. list-table:: Events (Python to window)
   :header-rows: 1
   :widths: 22 78

   * - Event
     - Meaning
   * - ``ready``
     - the circuit was built; the simulation starts
   * - ``scope``
     - new samples of the signals followed by scopes and probes
   * - ``widgets``
     - new values of the output widgets
   * - ``currents``
     - the current into every pin of every element
   * - ``status``
     - circuit time, speed, state (running, paused...)
   * - ``log`` / ``error``
     - messages of the model (``print``) and errors
   * - ``end``
     - the session ended

Because the simulation is an ordinary PyAMS circuit, everything that works in a normal
transient analysis works here: the models of the library, your own Python models,
digital elements, ``ddt`` and ``idt``, and the control blocks.

.. note::

   The live simulation needs Python with the PyAMS library, like every simulation of the
   application. The badge in the panel header shows **Python** when the circuit can run, and
   **Demo** when nothing is bound to the model (see below).


What you can see
----------------

Scopes
~~~~~~

A **Live Scope** is an oscilloscope placed in the schematic (it is an element of the page, saved
in the file with its settings; the curves themselves are never saved). Select it to edit its
properties in the properties panel:

* **Display**: *Mode* (``YT`` or ``XY``), background (dark or light), line width, grid, labels.
* **Time & Trigger**: *Time / div*, trigger mode (*Auto*, *Normal*, *Single* or *Free run*),
  the source channel, the edge (*Rising* or *Falling*) and the level.
* **Channels**: *Add channel*; for every channel the **signal** (a node name such as ``out``, or an
  element quantity such as ``R1.I``), the colour, *Units / div*, *Offset* and *Invert*.

Several scopes can show the same signal. In ``XY`` mode the first two channels draw a Lissajous
figure or a characteristic curve (for example the current of a diode against its voltage).

.. figure:: img/current_flow.png
   :width: 100%
   :align: center

   A half-wave rectifier: the scope on the right shows the input (yellow) and the
   output (cyan) of the diode.

Probes
~~~~~~

The **probes** of the schematic are alive too: while the simulation runs, a probe that has a signal
shows its changing value (for example ``R1.I=2.1mA``; a digital signal shows 0 or 1). When the
simulation stops, the probe goes back to its normal text; nothing is saved.

Widgets
~~~~~~~

The **widgets** are the controls and the indicators drawn in the *symbol editor*: LED, 7-segment
display, switch, push button, slider, rotary knob, SPST / SPDT / push switch, gauge, bar and value
display, and the relay contacts (*automatic switch*). Each one has a **reference** (``sw``, ``led``...)
and, in the schematic, the full name ``<part>.<widget>`` such as ``S1.sw`` or ``D3.led``.

* An **input** widget (switch, button, slider, knob) is operated with the mouse during the
  simulation. Its value is sent to the model, which must have a *Binding* to a parameter (set in the
  symbol editor, *Binding* section of the properties).
* An **output** widget (LED, 7-segment, gauge, bar, value) shows a quantity of the model, for example
  the voltage of a node or the value of a parameter, with a *scale* and an *offset*.

.. figure:: img/run_widgets.png
   :width: 100%
   :align: center

   *Logic Gates with Switches and LEDs*. The list in the panel gives the value of every widget:
   ``S1.sw`` and ``S2.sw`` are the inputs, ``D1.led`` to ``D5.led`` the outputs. Clicking the two
   switches changes the gates' inputs and the LEDs follow immediately.

When a circuit has no widget, no scope channel and no probe bound to the model, the buttons run a *Demo*:
the widgets and scopes are fed with test signals, to try their look. The badge of the panel then says
**Demo**.


.. _live-current:

Current flow
------------

Tick **Current flow** and every wire and every pin of the circuit shows small moving dots:

* the dots move in the direction of the **conventional current** (from plus to minus);
* the **speed** grows with the size of the current: the dots stop below 1 µA and reach their full speed
  at 100 mA, the scale being logarithmic, so a small current is visible as a slow movement
  and the dots slow down gradually when the current falls;
* the dots stay on the wires that carry no current, motionless, so that you can tell that a wire
  is connected but quiet.

.. figure:: img/current_flow.png
   :width: 100%
   :align: center

   Half-wave rectifier with the current flow switched on. While the input is positive, the dots
   run through the diode D1 and the resistor R1, and the branch of D2 and R2 is still.

How it is computed
~~~~~~~~~~~~~~~~~~

At every step the solver knows the current that enters each pin of each element. PyAMS asks for
them *before* the state of the step is committed (so the current of a capacitor is the true one,
:math:`i = C\,dv/dt`), and sends them in the ``currents`` event. The window then distributes the
currents over the wires:

1. The wires that have the same **net name** form one electrical node, even when they are drawn as
   several separate wires meeting at a junction.
2. The wires of the node are cut at the junctions and at the pins into short segments, and a
   spanning tree is built over them.
3. The current of each segment follows from Kirchhoff's current law: it is the sum of the pin currents
   in the part of the tree behind it.

The pin currents add up to zero for every element, so the current that leaves one element always
arrives in another one. The reference ``0`` (ground) gets the opposite of the sum of the others.

The layer of dots is only drawn on the screen: it is not saved in the file and it is removed when the simulation stops.


.. _live-editing:

Editing the circuit while it runs
---------------------------------

You do not have to stop the simulation to change the circuit. What happens depends on the kind of
change:

* **The parameters of an element** typed in the drawing (for example the value ``R=50Ω`` of a resistor):
  the new values are sent to the running simulation with the ``setparams`` command, and the simulation
  goes on.
* **The structure of the circuit** (an element or a wire is added or deleted): the simulation cannot go on
  with the old circuit. The panel shows an orange bar, *Circuit changed - restarting in 2 s...*, with the
  button **Restart now**, and the simulation is restarted with the new circuit.

.. figure:: img/edit_param.png
   :width: 100%
   :align: center

   The half-wave rectifier running with the current flow switched on. The parameters of its elements
   (``R2=50Ω``, ``R1=100Ω``, ``Va=10V``...) are edited in the drawing while it runs.

.. figure:: img/edit_structure.png
   :width: 100%
   :align: center

   The resistor R2 and a wire were deleted: the panel announces the restart of the simulation
   and offers *Restart now*.


Demo circuits
-------------

The folder ``demo/live`` of the Start Page has these circuits:

.. list-table::
   :widths: 32 68

   * - *RC Charge Discharge SPDT / SPST*
     - Click the switch: the capacitor charges and discharges, and the scope draws it.
   * - *Resistor divider*
     - A sine source and two resistors, with a scope on the input and the output.
   * - *Logic Gates with Switches and LEDs*
     - Two switches drive NOT, OR, NOR, XOR and XNOR gates; five LEDs show the outputs.
   * - *Relay Circuit*
     - Two relays and three lamps: close the switch SW1; a relay pulls in above 6 V and drops out below 2 V.
   * - *Chua's BJT*
     - Chua's chaotic oscillator built with transistors, on scopes in YT and XY modes.
   * - *Live Demo*
     - A model with a switch, a slider and a BOOST button (``LiveDemo.py``) to try every kind of widget.

The live() method of a model
----------------------------

A model can contain an optional method ``live(self)``, called after every accepted step, that writes output parameters
for the widgets. For example the ``LED`` model writes its brightness ``lit``, and the ``Relay`` model writes the position
of its armature ``act``:

.. code-block:: python

    class LED(model):
        ...
        def live(self):
            self.lit = min(1.0, max(0.0, self.I / self.Iref))

``live()`` is called only by the live simulation and does not change the result of any other analysis.

See also
--------

* The transient analysis of PyAMS and its ``on_step`` callback, which lets Python code observe and
  control a normal (non-live) simulation.
* The control library (*Control*, *Control/Math*, *Control/Source*), whose blocks work in the live
  simulation like any other element.
