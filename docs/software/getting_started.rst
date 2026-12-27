Getting started
===============

This page takes you from the installation of PyAMS to your first simulation, in a few minutes.

.. figure:: img/start_page.png
   :width: 90%
   :align: center

   The **Start page** that opens with the application: new circuit, new symbol, open a file, the recent files and
   the examples.

.. contents:: On this page
   :local:
   :depth: 1

Requirements
------------

* Windows 10/11 (x64) or Linux (x64).
* Python 3 with ``numpy`` and ``matplotlib``. The application already contains the ``pyams`` library, so
  ``pyams-lib`` does **not** have to be installed with pip.

If you do not have Python, or you prefer not to change your system Python, use the
:doc:`Python Manager <python_manager>`: it installs a private Python inside the application, with
``numpy`` and ``matplotlib``, in a few clicks.

Install
-------

1. Download PyAMS from https://pyams.sf.net.
2. On Windows, run the installer, or use the portable version. On Linux, use the AppImage or the ``.deb`` package.
3. Start **PyAMS**.

The Start page shows the version of the application, the links to the documentation, the website and the support
page, and, for each of **New Circuit**, **New Symbol** and **Open File...**, its keyboard shortcut.

Check Python
------------

The status bar at the bottom of the window shows the Python that PyAMS uses.

.. figure:: img/status_ok.png
   :width: 70%
   :align: center

   Python is found: the version is shown at the right end of the status bar, next to the zoom and the position
   of the pointer.

If Python is not found automatically, the indicator says **Python: not found**:

.. figure:: img/status_missing.png
   :width: 70%
   :align: center

   Python is not found. Click the indicator to choose the interpreter or to open the Python Manager.

* click the Python indicator in the status bar, or open **Tools > Set Python Path...**, and choose the interpreter;
* **Tools > Check Python Environment** shows what is detected, and whether ``numpy`` and ``matplotlib`` are there;
* **Tools > Use Automatic Python Detection** returns to the automatic choice.

Your first simulation
---------------------

1. On the **Start page**, choose **New Circuit**, or open an example with **File > Open Example**.
2. Place the symbols of a circuit (see :doc:`schematic`): a source, two resistors and a ground.
3. Add an **analysis block** (see :doc:`analysis`), choose the type, the range and the signals to plot.
4. Run the analysis from the block. The waveforms appear inside the schematic, in an interactive plot.
5. Save with **Ctrl+S**. A circuit is a ``.dcs`` file, and a symbol is a ``.sym`` file.

.. figure:: img/first_circuit.png
   :width: 100%
   :align: center

   The demo *Resistor divider*: two resistors, a source and a ground. The two **probes** (dark labels
   joined to the circuit by a dashed line) show the current of R1 and the voltage of the node ``out``.

.. tip::

   The quickest way to learn is to open the demos (**File > Open Example**), run them and change a value.
   They are listed in :doc:`demos`.

Projects
--------

There is no project file. The **folder of the open file is the project**:

* its ``.sym`` symbols appear in the symbols library under **Project**;
* its Python models (``.py`` files) can be chosen as the model of a symbol (see :doc:`models`);
* when a circuit runs, the project folders that contain ``.py`` files are added to ``PYTHONPATH``,
  so ``from MyResistor import MyResistor`` works.

Where to go next
----------------

.. list-table::
   :widths: 30 70

   * - :doc:`interface`
     - The window: tabs, icon row, side panels, menus.
   * - :doc:`schematic`
     - Place parts, draw wires, notes and formulas.
   * - :doc:`analysis`
     - DC, time and AC analyses, plots, probes, digital waveforms.
   * - :doc:`live`
     - Simulate in real time, with scopes, switches, LEDs and moving currents.
   * - :doc:`demos`
     - The ready-to-run circuits.

The VS Code extension
---------------------

The same editor is available as an extension of Visual Studio Code. It uses the same files (``.dcs`` and ``.sym``).
The plot dialog uses the *VS Code theme* where the application has a *Local theme*.
