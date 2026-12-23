"""Q1, Chapter 13, fig:scf-levels-add-up. The wrong and the right bill for helium."""
from _q1_13 import FILL, FULL, GAIN, KINETIC, POTENTIAL, STRUT, TOTAL, card, num, page, rows, tint

from chb.figlib import figure


@figure("q1-13-error-levels-add-up", size=(FULL, 2.6), kind="drawing",
        alt="Two bills. Left, crossed out in red: electron 1, minus 1.9437, its push 1.0258, electron 2, minus 1.9437, its push 1.0258, sum minus 1.836. Right, in green: electron 1, minus 1.9437, electron 2, minus 1.9437, the push of the pair 1.0258, sum minus 2.862.")
def bills(c):
    page(c, FULL, 2.6)
    t = {r["quantity"]: float(r["value_hartree"]) for r in rows("terms.csv") if r["atom"] == "He"}
    h, j = t["h1"], t["J11"]
    assert (round(h, 4), round(j, 4), round(2 * (h + j), 3), round(2 * h + j, 3)) == (-1.9437, 1.0258, -1.836, -2.862)
    one, push = ("electron 1 by itself", h, POTENTIAL), ("push on electron 1", j, KINETIC)
    two, again = ("electron 2 by itself", h, POTENTIAL), ("push on electron 2", j, KINETIC)
    for x, head, colour, items, total in ((0.2, "the sum of the levels", KINETIC, (one, push, two, again), 2 * (h + j)), (7.05, "the energy", GAIN, (one, two, ("push of the pair", j, KINETIC)), 2 * h + j)):
        card(c, x, 0.2, x + 6.2, 6.35, color=colour, r=0.15, width=1.1)
        c.text((x + 3.1, 5.9), rf"\textbf{{{head}}}", color=colour)
        for i, (words, value, tone) in enumerate(items):
            y = 5.0 - 0.8 * i
            c.rounded_rect(x + 0.25, y - 0.3, x + 5.95, y + 0.3, 0.08, color=None, fill=tint(tone, 0.86), layer=FILL)
            c.text((x + 0.45, y), STRUT + words, pos="right", gap=0)
            c.label((x + 5.75, y), num(value), pos="left", gap=0)
        c.segment((x + 0.25, 1.45), (x + 5.95, 1.45), color=TOTAL, width=1.0)
        c.text((x + 0.45, 0.95), "sum, in $E_\\mathrm{h}$", pos="right", gap=0)
        c.label((x + 5.75, 0.95), num(total, 3), pos="left", gap=0, size="normalsize")
    c.text((3.3, 0.47), "the push is in it twice", color=KINETIC, size="footnotesize", tick=True)
    c.text((10.15, 0.47), "the push is in it once", color=GAIN, size="footnotesize", tick=True)
