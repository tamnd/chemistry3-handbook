"""A1, Chapter 4, fig:spc-far-near. The shares of phosphoric acid and of citric acid on one scale of the pH, with brackets where a form
is more than 90 percent of the acid."""

from _a1_04 import CIT, CITRIC, LINE, PHOS, PHOSPHORIC, RIM, STRUT, page, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def wide(pka, k):
    """The part of the pH scale from 0 to 14 where the form k is more than 90 percent."""
    on = [p / 100 for p in range(1401) if shares(pka, p / 100)[k] > 0.9]
    return (on[0], on[-1]) if on else None


assert [wide(CITRIC, k) is None for k in range(4)] == [False, True, True, False]
assert all(wide(PHOSPHORIC, k) for k in range(4))
assert round(100 * max(shares(PHOSPHORIC, p / 100)[1] for p in range(1400)), 1) == 99.4


@figure("a1-04-far-and-near-constants", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two graphs of the shares against the pH from 0 to 14. For phosphoric acid each of the four forms has a wide plain at the top, with a bracket. For citric "
            "acid only the first and the last form reach 90 percent; the two in the middle are hills of 77 percent close together.")
def two(c):
    page(c, FULL, 3.4)
    for y0, pka, names, title, xs in ((4.95, PHOSPHORIC, PHOS, "phosphoric acid", (0.6, 4.67, 9.77, 13.6)), (0.95, CITRIC, CIT, "citric acid", (1.0, 3.94, 5.58, 10.5))):
        f = ph.Frame(c, (0, 14), (0, 100), box=(1.0, y0, 13.1, y0 + 2.45))
        f.axes("", "", "", "", xticks=range(0, 15, 2), yticks=(0, 50, 100), grid=True)
        for k in range(4):
            f.curve(lambda p, k=k, pka=pka: 100 * shares(pka, p)[k], color=LINE[k], width=2.1, n=400)
            part = wide(pka, k)
            if part:
                a, b = f(part[0], 100), f(part[1], 100)
                y = y0 + 2.68
                c.path([(a[0], y - 0.1), (a[0], y), (b[0], y), (b[0], y - 0.1)], color=RIM, width=1.2)
            x = f(xs[k], 0)[0]
            c.text((x, y0 + 2.98 if part else y0 + 2.2), STRUT + names[k], color=LINE[k] if k else "#4F74C4")
        c.text((f(9.77, 0)[0], y0 + 0.92), STRUT + title)
        c.text((0.1, y0 + 2.98), STRUT + "\\%", pos="right", color="mutedtext")
    c.text((7.05, 0.2), "pH", color="mutedtext")
