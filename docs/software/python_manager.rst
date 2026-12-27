Python Manager
==============

**Tools > Python Manager...** installs and manages the Python that PyAMS uses. It is useful when there is no Python on the
computer, when you do not want to change the system Python, or when pip does not work.

Python in use
-------------

.. figure:: img/python_manager.png
   :width: 70%
   :align: center

   The Python Manager with a working Python: the version, the interpreter, how it was selected, and the versions of
   ``pip``, ``numpy`` and ``matplotlib``.

The top of the window shows the interpreter in use. When no Python works, it says so and the installation below is the way to fix it:

.. figure:: img/python_manager_none.png
   :width: 70%
   :align: center

The top of the window shows the interpreter in use. **Use automatic detection** returns to the automatic choice, and
**Refresh** checks again.

Install Python from a compressed archive
----------------------------------------

The manager downloads a compressed Python (``.zip``, ``.tar.gz``...), unpacks it into the application folder and
uses it as the interpreter of PyAMS.

1. Choose a **Source**: the latest Python, 3.14, 3.13 or 3.12.
2. Or give a **Download address**, or choose an archive that is already on your computer (**Choose archive...**).
3. Leave **Install numpy and matplotlib afterwards** checked: PyAMS needs them.
4. Click **Download and install**. A progress bar and a log show the work, and **Cancel** stops it.

Install only from sources that you trust.

A private Python is also a way around "externally managed" system Pythons, where ``pip install`` is refused.

Packages (pip)
--------------

Install or remove packages of the interpreter in use by typing their names (for example ``numpy scipy``), or use:

* **Install numpy + matplotlib**;
* **Upgrade pip, numpy, matplotlib**;
* **List installed**.

When pip fails
--------------

An antivirus or a proxy can break the connection of Python (pip reports *Connection broken*). Check
**Use the application's internet connection for pip**: pip then goes through a local relay to PyPI that uses the
connection of the application.
