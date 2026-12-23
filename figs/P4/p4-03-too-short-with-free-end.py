"""P4, Chapter 3, fig:hon-too-short-with-free-end. k of run 26 with a free end, when only the first part of the run is used."""

from _p4_03 import FORWARD, FULL, GONE26, HIDDEN, K3, T26, fit, frame, gone, page

from chb.figlib import figure

UNTIL = (8, 9, 10, 12, 14, 16, 18, 22, 26, 30, 38)
FITS = {t: fit(gone, T26[T26 <= t], GONE26[T26 <= t], (330, 340, 0.09)) for t in UNTIL}
assert [f"{FITS[t].u[2]:.4f}" for t in (8, 10, 16, 38)] == ["0.0055", "0.0025", "0.0011", "0.0003"]


@figure("p4-03-too-short-with-free-end", size=(FULL, 2.4), kind="graph",
        alt="k against the time at which the run was stopped, from 8 to 38 minutes. At 8 minutes the dot is at 0.088 with a bar of 0.0055 to each side. "
            "The bars get shorter with each later stop, and from 22 minutes on all dots lie on the line of the whole run at 0.0923.")
def bars(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 40), (0.080, 0.100), (1.5, 0.95, 11.6, 5.3))
    f.axes("t", "k", "min", "1/min", xticks=(0, 10, 20, 30, 40), yticks=(0.080, 0.085, 0.090, 0.095, 0.100), over=0.2,
           yticklabels=("0.080", "0.085", "0.090", "0.095", "0.100"))
    c.segment(f(0, K3), f(40, K3), color=FORWARD, width=0.9)
    f.errorbars(UNTIL, [FITS[t].b[2] for t in UNTIL], yerr=[FITS[t].u[2] for t in UNTIL], color=HIDDEN, r=2.0)
    c.text(f(28, 0.0957), "the whole run: 0.0923", pos="center", color=FORWARD)
