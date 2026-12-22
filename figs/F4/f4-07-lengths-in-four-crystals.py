"""F4, Chapter 7, fig:arr-lengths. The two bonds from carbon to oxygen in one acid and three acetates, from crystals in the COD."""

from _f4_arrows import INK
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure

H = 2.15
# pm: cod2008187, cod7229207, cod7229205, cod4500141
ROWS = [("acetic acid", 121.56, 132.08, "ink"), ("hydroxylammonium acetate", 124.62, 128.12, INK),
        ("ethylammonium acetate", 125.34, 126.71, INK), ("lithium acetate", 125.94, 125.94, INK)]
assert [round(b - a, 1) for _, a, b, _ in ROWS] == [10.5, 3.5, 1.4, 0.0]


@figure("f4-07-lengths-in-four-crystals", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four rows on an axis from 120 to 134 picometres, with two dots each. " + " ".join(
            f"{n}: {a} and {b}." for n, a, b, _ in ROWS) + " The dots of the acid are far apart and those of the three acetates "
            "come together near 126.")
def lengths(c):
    page(c, FULL, H)

    def x(pm):
        return 4.75 + (pm - 120) * 0.5

    for pm in range(120, 135, 2):
        c.segment((x(pm), 1.05), (x(pm), 4.75), color="light", width=0.6)
        c.text((x(pm), 0.75), str(pm), pos="center", color="muted")
    c.text((x(127), 0.25), "length of the bond, pm", pos="center", color="muted")
    c.segment((x(120), 1.05), (x(134), 1.05), width=0.8)
    c.text((12.6, 5.1), STRUT + "difference", pos="center", color="muted")
    for i, (name, a, b, colour) in enumerate(ROWS):
        y = 4.4 - 0.9 * i
        c.text((0.1, y), STRUT + name, pos="right", gap=0)
        if b > a:
            c.segment((x(a), y), (x(b), y), color=colour, width=1.4)
        for pm in {a, b}:
            c.circle((x(pm), y), 0.1, color=colour, fill=colour)
        c.text((12.6, y), f"{b - a:.1f}", pos="center", color=colour)
