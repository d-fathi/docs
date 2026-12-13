Designing symbols
=================

A symbol is saved in a ``.sym`` file. It gives a part its drawing, its pins, its visible parameters and the
Python **model** that is simulated. Create one with **File > New Symbol** (**Ctrl+Shift+N**).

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
     - A connection point of the symbol.
   * - Reference
     - **K**
     - The reference shown on the part (``R``, ``C``, ``Q``...).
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

Linking a symbol to a model
---------------------------

Select the **Model** element of the symbol and look at the **Model.name** property:

* **Select Model** lists the models of the library and the Python models of the project folder. The choice writes the
  name of the model and the import statement (for a project model, for example ``from MyResistor import MyResistor``).
* **Edit Model (.py)** opens the Python file of the model in the model editor.
* **New Model...** creates a model in the project folder and sets it as the model of the symbol.

See :doc:`models` for the model editor.

Glow
----

Any symbol can glow while it is lit in the live simulation. A *live polygon* has the properties **Glow when lit**
and **Glow size** (0 to 10), and the lines, polygons, rectangles and ellipses have **Glow with live shape**.
The LED symbols (Red, Green, Blue, Yellow) use it.
