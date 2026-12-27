The window
==========

PyAMS has one window with an **icon row**, a **tab bar**, up to four **side panels** and the **drawing area**.
This page names each part.

.. figure:: img/window_annotated.png
   :width: 100%
   :align: center

   The main window with a circuit open. The numbers are explained below.

.. list-table::
   :widths: 6 94

   * - **1**
     - The **icon row**: file and edit commands, then the tools of the drawing.
   * - **2**
     - The **tab bar**: one tab per open file.
   * - **3**
     - A **side panel**: here the *Symbols Library*.
   * - **4**
     - A second side panel, docked beside the first: here the *Properties* of the selected part.
   * - **5**
     - The **drawing area**, where the circuit, the notes and the plots are.
   * - **6**
     - The **status bar**: the file, the position of the pointer, the zoom and the Python in use.

Start page
----------

When PyAMS starts, the **Start page** offers **New Circuit**, **New Symbol**, **Open File...**, the list of
recent files and the examples. It can be shown again at any time with **File > Start Page** or **Help > Start Page**.

Tabs
----

Every file opens in its own tab. A dot on a tab means that the file has unsaved changes. Use
**Ctrl+Tab** and **Ctrl+Shift+Tab** to move between tabs, and **Ctrl+W** to close the active one. The **+** button
at the end of the tab bar creates a new circuit or symbol. The tabs can be dragged to change their order.

.. note::

   An example opened from the Start page is a *copy*: it opens as an untitled file, but it is not shown as
   modified, so closing it without any edit asks nothing. The bundled file is never changed.

Icon row
--------

One row of icons sits above the tabs.

.. figure:: img/icon_row.png
   :width: 100%
   :align: center

   The icon row of a circuit: File, Edit, then the drawing tools (symbols, wires, text, shapes, notes,
   analysis, live scope...).

* **File:** New, Open, Save, Save As, Close.
* **Edit:** Undo, Redo, Cut, Copy, Paste.
* **Drawing tools** of the active tab. The tools follow the tab: a circuit shows the tools of the schematic editor, a
  symbol shows the tools of the symbol editor.

The icons follow the state of the document: Cut and Copy are enabled only while something is selected, Paste only
when the clipboard holds a part of a schematic, Undo and Redo follow the history, and the Save icons are
disabled on the Start page. The tool in use is shown pressed. Hover an icon to see its name and its key.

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
panels side by side, as in the figure above (the Symbols and the Properties panels).

.. figure:: img/symbols_panel.png
   :width: 38%
   :align: center

   The **Symbols** panel with the category *Semiconductor* chosen.

The **Properties** panel changes with the selection. Select a part to see its reference, its model and its
parameters; select a wire to see its colour and its net name; select an analysis block to see its settings;
select nothing to see the properties of the page.

Status bar
----------

The status bar shows the file, the position of the pointer, the zoom and the Python in use. Click the Python indicator to
choose the interpreter or open the :doc:`Python Manager <python_manager>`.

.. figure:: img/status_ok.png
   :width: 70%
   :align: center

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
