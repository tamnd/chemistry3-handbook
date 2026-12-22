"""P2, Chapter 6, fig:fas-one-change-grid. The ten mixtures of 2019: each row changes one amount and keeps the other.

The amount of iodide is m0 of the paper: all the iodine atoms, because vitamin C turns the iodine of the Lugol's solution into
iodide before the clock starts.
"""

from _p2_06 import IODIDE, KERR, VITC

from chb.figlib import BACK, FULL, figure, tint

ROWS = ((1, "only the vitamin C changes"), (2, "only the iodide changes"))


@figure("p2-06-one-change-grid", size=(FULL, 3.4), kind="drawing",
        alt="Two rows of five glasses, each with two bars and the time of the switch. In the first row the bar of "
            "vitamin C grows and the bar of iodide stays: the times grow from 46 to 227 seconds. In the second row the "
            "bar of iodide grows and the bar of vitamin C stays nearly the same: the times fall from 461 to 21 seconds.")
def one_change_grid(c):
    step, w, h, unit = 5.6, 3.6, 4.2, 0.29             # unit: height of 1 mmol/L
    for j, (part, words) in enumerate(ROWS):
        y = 7.6 * (1 - j)
        rows = [i for i in range(len(KERR["part"])) if KERR["part"][i] == part]
        c.text((0, y + h + 0.95), words, pos="right", gap=0)
        for n, i in enumerate(rows):
            x = n * step
            c.path([(x, y), (x + w, y), (x + w, y + 0.9 * h), (x, y + 0.9 * h)], color=None, fill="light!30",
                   closed=True, layer=BACK)
            c.path([(x - 0.1, y + h), (x, y + h - 0.1), (x, y), (x + w, y), (x + w, y + h - 0.1), (x + w + 0.1, y + h)],
                   width=0.8)
            for at, colour, key in ((0.45, VITC, "c0_mol_per_L"), (1.95, IODIDE, "m0_mol_per_L")):
                top = 1000 * KERR[key][i] * unit
                c.path([(x + at, y), (x + at, y + top), (x + at + 1.2, y + top), (x + at + 1.2, y)], color=colour,
                       fill=colour if colour == VITC else tint(colour, 0.6), closed=True, width=0.8)
            c.label((x + w / 2, y - 0.75), rf"{KERR['mean_s'][i]:.0f}\,\mathrm{{s}}", pos="center")
    x = 5 * step - 1.4
    c.text((x, 9.2), "vitamin C", pos="right", color=VITC, gap=0)
    c.text((x, 8.2), "iodide", pos="right", color=IODIDE, gap=0)
