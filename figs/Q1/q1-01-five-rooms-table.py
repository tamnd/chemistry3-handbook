"""Q1, Chapter 1, fig:col-five-rooms. The five rooms of the table with bars for the price, the pull and the sum."""

from _q1 import GREY, KINETIC, POTENTIAL, STRUT, TOTAL, page, tint
from _q1_01 import A0, price, pull, total

from chb.figlib import FULL, figure

ROOMS = [A0 / 4, A0 / 2, A0, 2 * A0, 4 * A0]
assert [round(total(r), 1) + 0 for r in ROOMS] == [108.8, 0.0, -13.6, -10.2, -6.0]


@figure("q1-01-five-rooms-table", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="Five groups of bars for rooms of 13, 26, 53, 106 and 212 picometres. In the first the red bar for the price is twice as "
            "long as the green one for the pull. In the second both are equal, and the sum is zero. In the other three the green bar "
            "is longer, and the sum is lowest at 53 picometres, with minus 13.6 electronvolts.")
def five_rooms(c):
    page(c, FULL, 3.0)
    unit, y0 = 3.9 / 220, 3.0
    for e in (-100, 0, 100, 200):
        c.segment((1.1, y0 + unit * e), (13.3, y0 + unit * e), color="ink" if e == 0 else tint(GREY, 0.7), width=0.9 if e == 0 else 0.5)
        c.text((1.0, y0 + unit * e), f"{e}".replace("-", "−"), pos="left", gap=3, size="footnotesize")
    c.text((1.1, 7.25), "energy in eV", pos="right", gap=0)
    for k, r in enumerate(ROOMS):
        x = 2.3 + 2.45 * k
        for dx, e, colour in ((-0.55, price(r), KINETIC), (0, pull(r), POTENTIAL)):
            c.polygon([(x + dx - 0.2, y0), (x + dx + 0.2, y0), (x + dx + 0.2, y0 + unit * e), (x + dx - 0.2, y0 + unit * e)], fill=colour, color=None)
        s = total(r)
        c.segment((x + 0.3, y0 + unit * s), (x + 0.85, y0 + unit * s), color=TOTAL, width=2.6)
        c.text((x + 0.75, y0 + unit * s), ("+" if s > 1 else "") + (f"{s:.1f}" if abs(s) > 0.01 else "0").replace("-", "−"),
               pos="above" if s > -1 else "below", gap=4, size="footnotesize")
        c.text((x, 0.35), STRUT + f"{r:.0f} pm", pos="center")
    for x, colour, word in ((6.4, KINETIC, "price"), (8.3, POTENTIAL, "pull"), (10.1, TOTAL, "sum")):
        c.polygon([(x, 6.05), (x + 0.3, 6.05), (x + 0.3, 6.35), (x, 6.35)], fill=colour, color=None)
        c.text((x + 0.4, 6.2), STRUT + word, pos="right", gap=0)
