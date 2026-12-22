"""P2, Chapter 10, fig:sto-more-solid. Little and much solid in saturated water: the water is the same."""

from _p2_10 import block, box, spread

from chb.figlib import FULL, figure

IONS = {"Na+": 6, "Cl-": 6}


@figure("p2-10-misconception-more-solid", size=(FULL, 2.7), panels=2, kind="particles",
        alt="Two boxes. Left, a crystal of four ions on the floor and one arrow up and one down. Right, a crystal of thirty "
            "ions, with four arrows up and four down. Over each crystal float six sodium and six chloride ions.")
def more_solid(*panels):
    for c, (columns, rows, n, words) in zip(panels, ((2, 2, 2, "little solid"), (10, 3, 8, "much solid")), strict=True):
        box(c, 0, 0, 12.4, 9.4)
        w = (columns - 1) * 1.16
        block(c, 6.2 - w / 2, 0.75, columns, rows, pair=("Na+", "Cl-"), step=1.16)
        spread(c, IONS, 0.2, 5.4, 12.2, 9.2, seed=6 + columns, gap=0.2)
        y = 0.75 + (rows - 1) * 1.16 + 0.8
        for k in range(n):
            x = 6.2 + (k - (n - 1) / 2) * 1.3
            a, b = (x, y), (x, y + 1.3)
            c.arrow(*((a, b) if k % 2 else (b, a)), color="#0F6868" if k % 2 else "ink", width=1.6)
        c.text((6.2, -0.75), words)
        c.view(-0.2, 12.6, -1.3, 9.6)
