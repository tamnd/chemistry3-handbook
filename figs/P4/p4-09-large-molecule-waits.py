"""P4, Chapter 9, fig:alo-large-molecule-waits. The mean wait of a hot molecule with 1.5 times the threshold, for 2 to 12 springs."""

from _p4_09 import FULL, HOT, SMALL, frame, math, page, text

from chb.figlib import figure

H = 2.7


def wait(s):
    """In seconds, with ten million million swings per second."""
    return 1e-13 * 3.0 ** (s - 1)


SAID = {2: "0.3 ps", 3: "0.9 ps", 6: "24 ps", 12: "18 ns"}
assert [f"{wait(s):.1g}" for s in (2, 3)] == ["3e-13", "9e-13"] and (round(wait(6) * 1e12), round(wait(12) * 1e9)) == (24, 18)


@figure("p4-09-large-molecule-waits", size=(FULL, H), kind="graph",
        alt="The mean wait on powers of ten against the number of springs from 2 to 12. The dots lie on a straight line. With 2 springs it is 0.3 picoseconds, with 3 it is 0.9, with 6 it is 24 picoseconds and "
            "with 12 it is 18 nanoseconds.")
def waits(c):
    page(c, FULL, H)
    f = frame(c, (0, 13), (-13, -7), (1.7, 0.95, 10.6, 6.0))
    f.axes("s", r"\mathrm{wait}", "", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(-12, -9), yticklabels=(r"1\,\mathrm{ps}", r"1\,\mathrm{ns}"), over=0.3)
    c.path([f(s, math.log10(wait(s))) for s in (2, 12)], color=HOT, width=0.8)
    for s in range(2, 13):
        big = s in SAID
        c.circle(f(s, math.log10(wait(s))), 0.1 if big else 0.06, n=30, color=HOT, fill=HOT)
        if big:
            text(c, *f(s, math.log10(wait(s))), SAID[s], HOT, "above left" if s in (2, 12) else "below right", gap=4, size=SMALL)
