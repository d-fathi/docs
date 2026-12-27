Troubleshooting
===============

Python is not found
-------------------

The status bar shows that Python is not found:

.. figure:: img/status_missing.png
   :width: 70%
   :align: center

The status bar shows that Python is not found. Click the Python indicator, or use **Tools > Set Python Path...**, and
choose the ``python`` (``python.exe`` on Windows) of an installation that has ``numpy`` and ``matplotlib``. **Tools > Check
Python Environment** shows what the application detects. If you have no Python, install one with the
:doc:`Python Manager <python_manager>`.

``numpy`` or ``matplotlib`` is missing
--------------------------------------

Open the :doc:`Python Manager <python_manager>` and click **Install numpy + matplotlib**, or run ``pip install numpy matplotlib``.

pip: "Connection broken", or the download fails
-----------------------------------------------

An antivirus or a proxy is probably cutting the connection of Python. In the Python Manager, check **Use the
application's internet connection for pip**.

pip: "externally managed environment"
-------------------------------------

Some Linux systems refuse ``pip install`` in the system Python. Use a private Python from the Python Manager, or a
virtual environment, and select it with **Tools > Set Python Path...**.

The simulation fails
--------------------

* Read the message of the error dialog: errors of the model (a wrong parameter name, a missing terminal) are reported
  by the Python side with the name of the element.
* A circuit that does not converge: lower the step, use ``adaptive`` and ``order`` 2 in the options of the analysis
  block (see :doc:`analysis`), and add a small resistor or capacitor where a node would otherwise float.
* A regenerative circuit (a multivibrator, a Schmitt trigger) needs a start: a small offset or an initial voltage
  (``uic``, or the ``Ic`` parameter of ``CapacitorIc`` and ``InductorIc``).

*Select Model* stays on "Loading models..."
-------------------------------------------

Older versions searched a very large folder without limit. Update to the latest version of the software.

A project model is not found
----------------------------

The folder of the open file is the project. Save the circuit first, and keep the Python file of the model in the same
folder (or in a sub-folder).

The live simulation does not move
---------------------------------

* A circuit without any widget, scope channel or probe bound to the model runs a *Demo* (see :doc:`live`). Add a scope
  and name its signals.
* ``(too slow)`` in the panel: increase the *Step* or choose a lower *Speed*.
* The *Current flow* dots do not appear: press **Stop** and **Run** again after tick the box, and check that the
  panel does not show a warning.

Report a problem
----------------

Use **Help > Report an Issue**, or https://github.com/d-fathi/PyAMS/issues, and say the version of the software
(**Help > About PyAMS**), the system, and attach the ``.dcs`` file if you can.
