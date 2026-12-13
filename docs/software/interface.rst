The window
==========

Start page
----------

When PyAMS starts, the **Start page** offers **New Circuit**, **New Symbol**, **Open File...**, the list of
recent files and the examples. It can be shown again at any time with **File > Start Page** or **Help > Start Page**.

Tabs
----

Every file opens in its own tab. A dot on a tab means that the file has unsaved changes. Use
**Ctrl+Tab** and **Ctrl+Shift+Tab** to move between tabs, and **Ctrl+W** to close the active one. The **+** button
at the end of the tab bar creates a new circuit or symbol.

Icon row
--------

One row of icons sits above the tabs:

* **File:** New, Open, Save, Save As, Close.
* **Edit:** Undo, Redo, Cut, Copy, Paste.
* **Drawing tools** of the active tab. The tools follow the tab: a circuit shows the tools of the schematic editor, a
  symbol shows the tools of the symbol editor.

The icons follow the state of the document: Cut and Copy are enabled only while something is selected, Paste only
when the clipboard holds a part of a schematic, Undo and Redo follow the history, and the Save icons are
disabled on the Start page.

Side panels
-----------

Four panels are docked on the left, beside the drawing, which shrinks to the remaining width:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Panel
     - Use
   * - **Symbols** (Place Component, **P**)
     - The library of symbols, grouped by category, with the project symbols under *Project*.
   * - **Properties / description**
     - The properties of the selected object. It opens automatically when a circuit or a symbol is first displayed;
       the button *Show Panel Description* closes and opens it.
   * - **List of elements**
     - The drawing elements in their stacking order; use it to change the order.
   * - **Live Simulation**
     - Controls of the live simulation (see :doc:`live`).

Click the button of a panel to open or close it. Hold **Shift** or **Ctrl** while clicking to open several
panels side by side.

Status bar
----------

The status bar shows the Python in use. Click it to choose the interpreter or open the
:doc:`Python Manager <python_manager>`.

Menus
-----

.. list-table::
   :header-rows: 1
   :widths: 15 85

   * - Menu
     - Commands
   * - **File**
     - New Circuit, New Symbol, Open, Open Recent, Open Example, Save, Save As, Show in Folder, Start Page, Close Tab, Exit.
   * - **Edit**
     - Undo, Redo, Cut, Copy, Paste.
   * - **View**
     - Zoom In, Zoom Out, full screen, Next Tab, Previous Tab, Reload Editor.
   * - **Tools**
     - :doc:`Python Manager <python_manager>`, Check Python Environment, Set Python Path, Use Automatic Python
       Detection, New Python Model (**Ctrl+Shift+M**), Open Examples Folder.
   * - **Help**
     - PyAMS Documentation, PyAMS Website, Support PyAMS on Patreon, Report an Issue, Start Page, About PyAMS.

The full list of keys is in :doc:`shortcuts`.
