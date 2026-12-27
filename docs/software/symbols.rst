Designing symbols
=================

A symbol is saved in a ``.sym`` file. It gives a part its drawing, its pins, its visible parameters and the
Python **model** that is simulated. Create one with **File > New Symbol** (**Ctrl+Shift+N**).

.. figure:: img/symbol_editor.png
   :width: 100%
   :align: center

   The symbol editor with the *Diode* symbol: the icon row shows the tools of a symbol, and the properties of
   the symbol are in the panel on the left.

The symbol editor
-----------------

The symbol editor has the same window as the schematic editor, with the tools of a symbol:

.. list-table::
   :header-rows: 1
   :widths: 35 15 50

   * - Tool
     - Key
     - Use
   * - Line (polyline), polygon, rectangle, arc, ellipse
     - **L**, **Y**, **R**, **A**, **E**
     - The drawing of the symbol.
   * - Closed path with curved segments
     -
     - A filled shape with curved sides.
   * - Text
     - **T**
     - Fixed text.
   * - Pin
     - **I**
     - A connection point of the symbol (the green squares in the figure).
   * - Reference
     - **K**
     - The reference shown on the part (``R``, ``C``, ``Q``...). It is ``D?`` in the figure.
   * - Parameter
     - **J**
     - Shows the value of a parameter of the model next to the symbol.
   * - Init parameter, method parameter
     -
     - A parameter that is given as an argument of the constructor (``Model(a, b, name=value)``), or set with a method
       (``El.setName("value")``).
   * - Model
     - **D**
     - The Python model of the symbol (see below).
   * - Live widget
     -
     - A widget bound to a parameter, signal or pin, for the :doc:`live simulation <live>`.

Rotate (**Shift+R**) and flip (**Shift+V**, **Shift+H**) work on the selected shapes.

A typical symbol is drawn in four steps: draw the shape, add a **pin** at each end (the first point of a pin is
the connection point, the rest is its stub), add the **reference**, then add one **parameter** text for each value
that must be visible on the schematic (``R=1k``).

The properties of a symbol
--------------------------

Select nothing (click on an empty place) to see the properties of the symbol itself:

.. figure:: img/symbol_props.png
   :width: 38%
   :align: center

   The properties of the symbol.

* **Page.width / Page.height**: the size of the symbol page.
* **File name** and **Reference**: the name of the ``.sym`` file and the letter of the references (``D1``, ``D2``...).
* **Device.type**: ``PyAMS`` for a Python model of the library, ``SPICE`` for a SPICE device, ``std`` for the standard
  parts (ground, port).
* **Model.name**, **Model.file** and **Model.Parameters**: the link with the model, explained below.

Linking a symbol to a model
---------------------------

Use the **Model.name** property:

* **Select Model** lists the models of the library and the Python models of the project folder. The choice writes the
  name of the model and the import statement (for a project model, for example ``from MyResistor import MyResistor``).
* **Edit Model (.py)** opens the Python file of the model in the model editor.
* **New Model...** creates a model in the project folder and sets it as the model of the symbol.
* **Modify Parameters** edits the default values of the parameters of the model.

.. figure:: img/select_model.png
   :width: 65%
   :align: center

   **Select Model**: the list of the models, and the source of the chosen one (here ``Diode.py``) with its
   description.

See :doc:`models` for the model editor.

Glow
----

Any symbol can glow while it is lit in the live simulation. A *live polygon* has the properties **Glow when lit**
and **Glow size** (0 to 10), and the lines, polygons, rectangles and ellipses have **Glow with live shape**.
The LED symbols (Red, Green, Blue, Yellow) use it.

Widgets in a symbol
-------------------

A symbol can contain **live widgets**: LED, 7-segment display, switch, push button, slider, knob, gauge, bar, value
display and relay contacts. Each widget has a reference and, in the properties, a **Binding** to a parameter, a signal
or a pin of the model. During the :doc:`live simulation <live>` the output widgets show the model, and the
input widgets drive it. The demo *Logic Gates with Switches and LEDs* is made with them.
