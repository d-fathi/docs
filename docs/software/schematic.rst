Drawing a circuit
=================

A circuit is drawn in a **schematic editor** and saved in a ``.dcs`` file. This page describes how to place
parts, connect them and set their values. The analysis blocks are described in :doc:`analysis`.

.. contents:: On this page
   :local:
   :depth: 1

Placing parts
-------------

1. Open the **Symbols** panel (**P**). The symbols are grouped by category:

   .. list-table::
      :header-rows: 1
      :widths: 25 75

      * - Category
        - Content
      * - **Basic**
        - Resistor, capacitor, inductor, transformer, controlled sources, switches, relays, transmission line...
      * - **Source**
        - DC, sinusoidal, AC, exponential, piece-wise linear and trapezoid (pulse) voltage and current sources.
      * - **Semiconductor**
        - Diodes (Zener, tunnel, LED), diode bridge, BJT, MOSFET, JFET, thyristor, diac, UJT, IGBT.
      * - **Analog ICs**
        - Op-amp, comparator, 555 timer.
      * - **Digital**
        - Clock, gates, latches, flip-flops, counters, registers, multiplexers, adders...
      * - **Mixed-Signal**
        - ADC and DAC.
      * - **Control**
        - Block-diagram elements in volts: gain, integrator, derivative, sums, PID, transfer functions, saturation, delay,
          sample and hold. Its sub-lists **Control/Math** (multiplier, division, power, Exp, Log, trigonometric functions...)
          and **Control/Source** (step, ramp, constant, sine, square, sawtooth...) are in the same panel.
          See :doc:`/models/control/index`.

   .. figure:: img/symbols_panel.png
      :width: 38%
      :align: center

      Choose the category in the list at the top; each symbol is shown with its name.

2. Click a symbol to pick it up and click in the drawing to place it. The symbols of the *Project*
   category come from the ``.sym`` files of the folder of the circuit.
3. Rotate a selected part with **Shift+R**, and flip it with **Shift+V** (vertical) or **Shift+H** (horizontal).
   The same commands are in the popup menu of the schematic (right mouse button) when a single symbol is selected.

Every part has a **reference** (``R1``, ``C1``...) and parameters. Select a part to see them in the **Properties**
panel, and change the values there. Values accept engineering prefixes (``4.7k``, ``100n``).

.. figure:: img/symbol_props.png
   :width: 38%
   :align: center

   The properties of a symbol: its file name, its reference, the model and the button **Modify Parameters**.
   (The same panel is shown in the symbol editor, see :doc:`symbols`.)

Wires, buses, ground and ports
------------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Tool
     - Key
     - Notes
   * - Wire
     - **W**
     - Click to start a wire and click to add points. **Esc** or the right mouse button
       ends the wire being drawn, and the tool stays active for the next wire.
   * - Bus
     - **B**
     - A wire or pin named ``D[0:7]`` is a bus of 8 lines. The width of buses is checked between pins and wires.
   * - Ground
     - **N**
     - A ground symbol.
   * - VCC power
     - **U**
     - A supply symbol.
   * - Port
     - **O**
     - A port symbol.

When you move a part, its wires stay attached to the pins; a wire that is no longer straight is broken into
horizontal and vertical segments. Two wires that meet end to end become one wire, and junction dots are drawn
where a branch really leaves another wire.

Select a wire to edit it:

.. figure:: img/wire_props.png
   :width: 38%
   :align: center

   The properties of a wire: the **Stroke** colour, the **Reference** (the name of the net), **Diagonal**
   (allow slanted segments) and **Show name**.

The **Reference** of a wire is the **name of the net**. Wires that carry the same name are the same electrical node,
even if they are drawn apart. The names are the signals that you choose in the analysis outputs and in the scopes
(``in``, ``out``...), and ``0`` is the ground. **Show name** writes the name of the net on the drawing.

Copy, cut and paste
-------------------

**Ctrl+C**, **Ctrl+X** and **Ctrl+V** work on the selection. After **Paste**, the copied items follow the mouse
pointer, snapped to the grid, until you click to place them (**Esc** or the right mouse button cancels). A pasted
symbol whose reference already exists gets the next free one (R1 becomes R3).

Other drawing elements
----------------------

Besides the electrical parts, the schematic accepts drawing and documentation elements:

* **Text** (**T**), rectangle (**R**), arc (**A**), polyline (**L**), polygon (**Y**), ellipse (**E**).
* **Formula** (**F**): a mathematical formula written in LaTeX and drawn with KaTeX (works offline). Double click it
  to edit it.
* **HTML mode** (**M**): a note written in HTML. Formulas can be written with KaTeX, and work offline.
  Notes are displayed as thumbnails and can be zoomed. The pencil button of a note opens its code editor.
* **Command line**: a block of Python code. Its default text is ``circuit.setOutPuts(" ")``,
  ``circuit.analysis(mode="op")`` and ``circuit.run()``, an operating-point analysis.
* **Analysis** block, **Probe** (**Z**) and **Live scope**: see :doc:`analysis` and :doc:`live`.

.. figure:: img/analysis_block.png
   :width: 85%
   :align: center

   A schematic with the notes and the result of the analysis in the same page: the circuit, an HTML note (right) and
   the plot of the analysis block (below).

Probes
~~~~~~

The **probe** tool (**Z**) puts a small label on a wire or a part. It shows the value of a signal: the voltage of a
net, or the current or the voltage of an element. A probe is joined to its signal by a dashed line.

.. figure:: img/probes.png
   :width: 70%
   :align: center

   Two probes: the current of R1 (orange, ``R1.I``) and the voltage of the node ``out`` (green).

The values come from the operating point (see :ref:`probes-op`) or, during a :doc:`live simulation <live>`, they
change with the circuit.

View
----

* **+** and **-** (or **Ctrl+=** and **Ctrl+-**) zoom in and out.
* **G** shows or hides the grid. Pasted parts, wires and texts are placed on the grid (multiples of 5).
* The rulers use the colours of the application.
* The **List of elements** panel and **Ctrl+]**, **Ctrl+[** (forward, backward), **Ctrl+Shift+]**,
  **Ctrl+Shift+[** (front, back) change the stacking order of the selected element.

Tips
----

* Name the nets that you want to plot (``in``, ``out``): the analysis outputs and the scopes list them by name.
* One ground (``0``) is needed in every circuit.
* A part has a reference that is unique in the circuit; a pasted part gets a new one.
* Save often with **Ctrl+S**. The dot on the tab shows that the file has changes.
