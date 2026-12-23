"""P4, Chapter 6, fig:nev-check-fair. Three runs, to judge if a steady state is fair."""

from _p4_06 import FULL, HIDDEN, USED, course, frame, page

from chb.figlib import figure

RUNS = ((0.5, 15), (1, 2), (0.02, 0.5))                # k1 and k2, 1/h, for 3 hours
assert max(course(0.5, 0, 15, t / 50)[1] for t in range(150)) < 0.035
assert 0.24 < max(course(1, 0, 2, t / 50)[1] for t in range(150)) <= 0.25 and round(course(0.02, 0, 0.5, 3)[1], 2) == 0.03


@figure("p4-06-check-fair", size=(FULL, 2.1), kind="graph",
        alt="Three graphs of A and B over 3 hours. In run 1 A falls to 0.22 and B is a thin curve near zero that is there almost from the start. In run 2 B "
            "rises to a quarter and falls slowly. In run 3 A stays near 1 and B climbs slowly over the whole picture to 0.03.")
def check(c):
    page(c, FULL, 2.1)
    for i, (k1, k2) in enumerate(RUNS):
        x = 0.8 + 4.55 * i
        f = frame(c, (0, 3), (0, 1.0), (x, 0.8, x + 2.7, 4.2))
        f.axes("t", "", "h", "", xticks=range(4), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.25)
        f.curve(lambda t, k1=k1, k2=k2: course(k1, 0, k2, t)[0], 0, 3, color=USED)
        f.curve(lambda t, k1=k1, k2=k2: course(k1, 0, k2, t)[1], 0, 3, color=HIDDEN, width=1.8)
        c.text((x + 1.35, 4.95), f"run {i + 1}", pos="center")
        ta, tb = ((1.4, 1.6), (0.6, 1.7), (1.5, 2.4))[i]
        c.label(f(ta, course(k1, 0, k2, ta)[0]), "\\mathrm{A}", pos="above right" if i < 2 else "below", gap=3, color=USED)
        c.label(f(tb, course(k1, 0, k2, tb)[1]), "\\mathrm{B}", pos="above right", gap=3, color=HIDDEN)
