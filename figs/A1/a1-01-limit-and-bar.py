"""A1, Chapter 1, fig:qst-limit. Four results with their doubt beside one limit."""

from _a1_01 import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LIMIT, SHIPS = 20, ((12, 2, "yes"), (19, 2, "we cannot say"), (21.5, 2, "we cannot say"), (28, 2, "no"))
for value, u, word in SHIPS:
    inside = abs(value - LIMIT) <= 2 * u
    assert word == ("we cannot say" if inside else "yes" if value < LIMIT else "no")


@figure("a1-01-limit-and-bar", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four results against a limit of 20 micrograms in a kilogram. 12 plus or minus 2 lies far below, the answer is yes. 19 and 21.5, each plus or "
            "minus 2, have thin bars that cross the limit, the answer is: we cannot say. 28 plus or minus 2 lies far above, the answer is no.")
def limit(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 4), (0, 35), box=(1.35, 1.0, 13.1, 6.2))
    c.polygon([f(0, 20), f(4, 20), f(4, 34), f(0, 34)], fill="#FBE9ED", color=None, layer=0)
    c.text((1.6, 6.35), STRUT + r"aflatoxin, $\mu$g/kg", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(), yticks=(0, 10, 20, 30), grid=False)
    c.segment(f(0, LIMIT), f(4, LIMIT), color="#BE123C", width=1.4)
    c.text(f(3.98, LIMIT), STRUT + "the limit", pos="above left", color="#BE123C")
    for k, (value, u, word) in enumerate(SHIPS):
        x = k + 0.5
        p, colour = f(x, value), {"yes": "#0F6868", "no": "#BE123C"}.get(word, "#374151")
        c.segment(f(x, value - 2 * u), f(x, value + 2 * u), color=colour, width=1.0)
        for s in (-2, 2):
            q = f(x, value + s * u)
            c.segment((q[0] - 0.14, q[1]), (q[0] + 0.14, q[1]), color=colour, width=1.0)
        c.segment(f(x, value - u), f(x, value + u), color=colour, width=5)
        c.circle(p, 0.13, n=30, fill="white", color=colour, width=1.4)
        c.text((p[0] + 0.25, p[1] + (-0.3 if value == 19 else 0.3 if value == 21.5 else 0)), STRUT + rf"${value} \pm {u}$", pos="right")
        c.text((p[0], 0.72), STRUT + f"ship {k + 1}", color="mutedtext")
        c.text((p[0], 0.27), STRUT + word, color=colour)
