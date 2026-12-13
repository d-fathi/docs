LaplaceZP
=========

.. code-block:: python

    from pyams.models import LaplaceZP

    X1 = LaplaceZP(inp, inn, outp, outn, zeros=None, poles=None, gain=1.0, dc_gain=None)

.. code-block:: text

    Laplace transfer function from zeros and poles (like ``laplace_zp``):

                     (s - z1)(s - z2) ... (s - zm)
        H(s) = K  -------------------------------      (m <= n)
                     (s - p1)(s - p2) ... (s - pn)

    Zeros and poles are in rad/s (complex numbers allowed, they must come in
    conjugate pairs).  K is ``Gain`` unless the DC gain is given.

        H = LaplaceZP("in", "0", "out", "0")
        H.setZeros([])
        H.setPoles([-1e3 + 2e3j, -1e3 - 2e3j])
        H.setGain(5e6)               # K of the formula above
        # or  H.setDcGain(1.0)       # choose K so that H(0) = 1

    or   LaplaceZP("in", "0", "out", "0", zeros=[], poles=[...], gain=5e6).
    The function is realised as a cascade of first / second order sections (real
    poles alone, complex pairs together; each zero group is attached to the
    nearest pole section), so high orders (elliptic, Butterworth ...) stay well
    conditioned.  Everything else (DC / AC / transient behaviour, limits) is
    described in LaplaceND.
