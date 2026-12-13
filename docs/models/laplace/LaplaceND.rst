LaplaceND
=========

.. code-block:: python

    from pyams.models import LaplaceND

    X1 = LaplaceND(inp, inn, outp, outn, num=None, den=None)

.. code-block:: text

    Laplace transfer function block (like ``laplace_nd`` of Verilog-AMS):

                  b_m s^m + ... + b_1 s + b_0
        H(s) = ----------------------------------   (m <= n, proper)
                  a_n s^n + ... + a_1 s + a_0

    The output voltage between (outp, outn) is  Gain * H(s) * (input voltage
    between (inp, inn)).  The input draws no current and the output is an ideal
    voltage source, so blocks can be cascaded freely.

    Coefficients are lists with the HIGHEST power first (as in scipy.signal):

        H1 = LaplaceND("in", "0", "out", "0")
        H1.setNum([1])
        H1.setDen([1e-3, 1])                 # 1 / (1 + 1e-3 s)

    or  LaplaceND("in", "0", "out", "0", num=[1], den=[1e-3, 1]).

    How it works.  H(s) is realised as a state-space system in controllable
    canonical form with n states.  Each state is an internal node of the
    circuit and its equation uses ddt():

        dz_k/dt = w0 z_(k+1)                       (k < n)
        dz_n/dt = w0 (u - sum e_i z_(i+1))
        y       = sum c_i z_(i+1) + d u

    (time is scaled by w0, the geometric mean of the pole magnitudes, so that
    high-order filters stay well conditioned).  LaplaceZP splits the function
    into a cascade of 1st / 2nd order sections (each with its own states), which
    keeps elliptic / Butterworth filters of high order well conditioned.  Consequences:
      * DC analysis / operating point: all derivatives are 0, so the states take
        their equilibrium values and the block gives exactly H(0) * u;
      * AC analysis gives exactly H(j w) (ddt is linearised);
      * transient runs use the normal BE / BDF2 integrator, zero initial state
        (at the operating point of the start of the run).

    Limits: only proper transfer functions (deg N <= deg D) are accepted;
    a pure delay e^(-sT) must be approximated by a rational (Pade) function.
    A pole at s = 0 (an integrator) is allowed; it gets a tiny leak (Leak) so the
    DC operating point exists (for a non-zero constant input the output is then
    huge, as for any ideal integrator).

    Parameters:
        Gain   extra gain factor multiplying the output   (1)
        Leak   relative leak of a pole at the origin      (1e-9)

Parameters
----------

.. list-table::
   :header-rows: 1
   :widths: 18 18 12 52

   * - Name
     - Default
     - Unit
     - Description
   * - ``Gain``
     - ``1.0``
     - –
     - Output gain
   * - ``Leak``
     - ``1e-09``
     - –
     - Relative leak of a pole at the origin
