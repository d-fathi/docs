Installation
============

PyAMS can be used in three ways. The software is the one to start with:

* the **PyAMS software**, a desktop application with everything included;
* the **extension for VS Code**, for people who prefer to work in VS Code;
* the **Python library** ``pyams-lib``, for people who prefer their own Python scripts.

Requirements
------------

* **Software:** Windows 10/11 (x64) or Linux (x64), and Python 3 with ``numpy`` and ``matplotlib``
  (the software can install them for you).
* **Library:** Python 3.8 or later (CPython or PyPy), on Linux, Windows or macOS, with
  `NumPy <https://numpy.org>`_ 1.20 or later and `Matplotlib <https://matplotlib.org>`_ 3.3 or later.

PyAMS software
--------------

1. Download PyAMS from https://pyams.sf.net.
2. On Windows, run the installer, or use the portable version. On Linux, use the AppImage or the ``.deb`` package.
3. Start PyAMS and check the Python shown in the status bar. See :doc:`software/getting_started`.

The software already includes the ``pyams`` library, so you do **not** need to install it with pip. It only needs
Python with ``numpy`` and ``matplotlib``. If you have no Python, or you prefer not to change your system Python, the
:doc:`Python Manager <software/python_manager>` installs a private one with these packages. If something goes wrong,
see :doc:`software/troubleshooting`.

Other ways to use PyAMS
-----------------------

VS Code extension
^^^^^^^^^^^^^^^^^

Install it from the VS Code Extensions view (search "PyAMS"), or from the
`Marketplace page <https://marketplace.visualstudio.com/items?itemName=PyAMS.PyAMS>`_. Like the software, it already
includes the ``pyams`` library and needs Python with ``numpy`` and ``matplotlib``:

.. code-block:: sh

    pip install numpy matplotlib

Python library
^^^^^^^^^^^^^^

.. code-block:: sh

    pip install pyams-lib

NumPy and Matplotlib are installed automatically. The names ``pyams-lib`` and ``pyams_lib`` are equivalent for pip.

To upgrade to the latest version:

.. code-block:: sh

    pip install --upgrade pyams-lib

Use a virtual environment (recommended):

.. code-block:: sh

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install pyams-lib

.. note::

   The version of ``pyams-lib`` on PyPI can be older than the library inside the software. See
   :doc:`software/versions`.
