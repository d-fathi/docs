Demos
=====

The application includes 49 ready-to-run circuits, and 7 more for the live simulation. Open one with **File > Open Example**, or open the folder with
**Tools > Open Examples Folder**. Most demos have an HTML note that explains the circuit and gives the expected result.


.. figure:: img/demo_gallery.png
   :width: 100%
   :align: center

   Some of the demos, with their results.

Basic circuits and filters
--------------------------

* Resistor divider
* RC Circuit Transient Analysis
* RLC Band-Pass Filter
* Chebyshev Low-Pass Filter
* filter
* AC Sample Analysis
* Half-Wave Rectifier
* Full-Wave Transformer (Diode)
* Full-Wave Bridge Rectifier with Transformer (Diode Bridge)
* Zener Diode DC Sweep
* Zener Diode Clipper

Amplifiers
----------

* Common-Emitter Amplifier
* Inverting Amplifier
* Current Mirror amplifier

Oscillators and waveform generators
-----------------------------------

* astable
* Astable by OpAmp
* Astable with 555 Timer
* 555 Monostable
* Relaxation Oscillator with Comparator
* Hartley Oscillator
* Colpitts Oscillator
* UJT Relaxation Oscillator
* DIAC Relaxation Oscillator
* Tunnel Diode Oscillator
* Tunnel Diode Oscillator (Bias Network)
* MOSFET Ring Oscillator
* vender pol
* Chua's BJT
* Chua's Circuit with Op-amps

Triggers and comparators
------------------------

* Schmitt Trigger
* BJT Schmitt Trigger

Digital and mixed-signal
------------------------

* Digital Counter and Flip-Flop with Wave Viewer
* Clocked 8-bit ADC and DAC with a Bus
* Mixed-Signal 8-bit ADC and DAC (Digital Models)

Control and block diagrams
--------------------------

Built with the **Control** library (see :doc:`/models/control/index`):

* Integrator and Derivative
* Nonlinear Blocks on a Sine Wave
* Amplitude Modulation
* First-order System
* Second-order System
* Closed-loop with PID
* Rate Limiter and Delay
* Sample and Hold and Hysteresis
* DC Motor Speed Control (PID)
* Van der Pol Oscillator (Control blocks)
* Lorenz Attractor (Control blocks)
* Chua's Circuit (Control blocks)
* Lotka-Volterra Predator-Prey (Control blocks)
* SIR Epidemic Model (Control blocks)
* Thermostat (Control blocks)

Live simulation (``demo/live``)
-------------------------------

* Live Demo (switch, slider and button)
* Relay Circuit
* Logic Gates with Switches and LEDs
* RC Charge Discharge SPDT
* RC Charge Discharge SPST
* Chua's BJT
* Resistor divider

How to use a demo
-----------------

1. Open it with **File > Open Example**. It opens as an untitled copy.
2. Read the HTML note: it explains the circuit and the expected result.
3. Run the analysis block, or open the :doc:`live simulation <live>` for the circuits of ``demo/live``.
4. Change a value in the **Properties** panel and run again. Use **Save As** to keep your version.

The same circuits are written as Python scripts in :doc:`../examples/index`.
