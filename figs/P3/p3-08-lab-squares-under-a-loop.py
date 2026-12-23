"""P3, Chapter 8, fig:fug-squares. The loop of van der Waals at 0.9 of the critical temperature on small squares."""

from _p3_08 import P, line, page, physics, turns, words

from chb.figlib import FULL, figure

T = 0.9
X0, X1, Y0, Y1 = 0.5, 2.8, 0.40, 0.80


@figure("p3-08-lab-squares-under-a-loop", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="The curve of van der Waals at 0.9 of the critical temperature on a net of small squares, volume 0.5 to 2.8 and pressure 0.40 to 0.80. It falls steeply to 0.42 at 0.72, climbs to "
            "0.72 at 1.53 and falls slowly to 0.59 at 2.8. No level line is drawn.")
def squares(c):
    page(c, FULL, 3.6)
    f = physics.Frame(c, (X0, X1), (Y0, Y1), box=(1.2, 1.1, 13.1, 8.4))
    for k in range(24):
        v = X0 + 0.1 * k
        c.segment(tuple(f(v, Y0)), tuple(f(v, Y1)), color="muted" if k % 5 == 0 else "light", width=0.7 if k % 5 == 0 else 0.6)
    for k in range(21):
        p = Y0 + 0.02 * k
        c.segment(tuple(f(X0, p)), tuple(f(X1, p)), color="muted" if k % 5 == 0 else "light", width=0.7 if k % 5 == 0 else 0.6)
    f.axes("", "", "", "", xticks=(0.5, 1, 1.5, 2, 2.5), yticks=(0.4, 0.5, 0.6, 0.7, 0.8), yticklabels=["0.40", "0.50", "0.60", "0.70", "0.80"], grid=False)
    lo, hi = turns(T)
    assert (round(lo, 2), round(P(lo, T), 2), round(hi, 2), round(P(hi, T), 2), round(P(2.8, T), 2)) == (0.72, 0.42, 1.53, 0.72, 0.59), (lo, hi, P(2.8, T))
    line(c, f, [(X0 + (X1 - X0) * k / 1500, P(X0 + (X1 - X0) * k / 1500, T)) for k in range(1501)], "ink", 2.0)
    words(c, 0.1, 8.85, r"pressure, $p/p_\mathrm{c}$", "mutedtext", pos="right")
    words(c, 7.1, 0.35, r"volume, $V/V_\mathrm{c}$")
