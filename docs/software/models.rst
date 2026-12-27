Python models
=============

Every symbol is linked to a Python **model**: a class that derives from ``model`` (see :doc:`../modeling`). The software
has a built-in Python editor to open, edit and create models without leaving the application.

Open the model of a symbol
--------------------------

* In a schematic, right-click a symbol and choose **Open Python Model**. The Python file of the model opens in the
  model editor, on the line of its ``class``. The command is disabled when the symbol has no Python model.
* Library models are found in ``pyams/models`` and project models in the opened folders.
* In the symbol editor, **Edit Model (.py)** under ``Model.name`` does the same.

The model editor
----------------

The editor is a single window with one tab per model.

.. figure:: img/model_editor.png
   :width: 90%
   :align: center

   The model editor. The warning at the bottom (*Undefined name 'Vt'*) was found while typing; the status bar
   counts the problems.

* It colours the Python syntax, and shows syntax errors and undefined names while you type: they are underlined in the
  code and listed at the bottom; click one to go to it.
* **Ctrl+S** saves.
* It has its own File and Edit menus: New Model, Open, Save As, Find/Replace, Go to Line, Comment and Next Problem.

Create a model
--------------

* **Tools > New Python Model...** (**Ctrl+Shift+M**) creates a model from an *analog*, *digital* or *blank* template.
* In the symbol editor, **New Model...** under ``Model.name`` creates a model in the project folder and sets it as the
  model of the symbol.

Choose a model for a symbol
---------------------------

**Select Model** (``Model.name``) shows the source of the chosen model and lists the library models and the Python models of the project folder, and writes the
import statement for you (for a project model, ``from MyResistor import MyResistor``). The search of the project folder is
limited (depth, number of folders, time and file size) and never enters a Python installation, a virtual environment
or a folder of installed packages, so the library models always appear, even if you open a very large folder.

.. figure:: img/select_model.png
   :width: 60%
   :align: center

   The **Select Model** dialog in the symbol editor.

A minimal model
---------------

A model is a Python class. This resistor is the model that the *Resistor* symbol uses:

.. code-block:: python

   from pyams.lib import model, signal, param
   from pyams.lib import voltage, current

   class Resistor(model):
       def __init__(self, p, n):
           self.V = signal('in', voltage, p, n)      # voltage between the pins
           self.I = signal('out', current, p, n)     # current through the part
           self.R = param(1000.0, 'Ω', 'Resistance')

       def analog(self):
           self.I += self.V / self.R                 # Ohm's law

The pins of the symbol are the arguments of ``__init__``, the ``param`` lines are the parameters that the symbol
shows, and ``analog()`` writes the equations. A digital model uses ``digital()`` instead. The complete guide is in
:doc:`../modeling`.

See also the reference of all the models in :doc:`../models/index`.
