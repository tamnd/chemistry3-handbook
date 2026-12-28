"""T4, Chapter 9, fig:crk-chain-of-ethane. The two steps of the chain that repeat, with their half-arrows, and the sum of one turn."""

from _t4_09 import FULL, GOOD, ROUND, arrow, figure, molecules, page, step, tint, words

H = 3.2


@figure("t4-09-chain-of-ethane", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. Step 1: an ethyl radical with three half-arrows gives ethene and a hydrogen atom. Step 2: the hydrogen atom takes a hydrogen "
            "from a fresh ethane and gives hydrogen gas and an ethyl radical. An arrow at the side leads the ethyl radical back to step 1. Below "
            "stands the sum of the turn: ethane gives ethene and hydrogen.")
def views(c):
    page(c, FULL, H)
    for name, y, what, x2 in (("ethyl-radical-loses-a-hydrogen-atom", 6.3, "step 1", 7.6), ("hydrogen-atom-and-ethane", 3.7, "step 2", 7.6)):
        m = step(name)
        words(c, 0.3, y + 1.2, what, pos="right", colour="accent")
        d1 = molecules.state(c, m, 1, (1.0, y), bond=1.2, letters="all")
        c.path([(6.35, y), (7.15, y)], color="ink", width=0.9, arrow="->")
        d2 = molecules.state(c, m, 2, (x2 + 0.15, y), bond=1.2 if what == "step 1" else 1.05, letters="all")
        if what == "step 1":
            mid = (d2.at[0][0] + d2.at[1][0]) / 2
            c.rounded_rect(d2.box[0] - 0.12, y - 0.42, d2.at[1][0] + 0.72, y + 0.42, 0.12, color=GOOD, width=1.0, fill=tint(GOOD, 0.9), layer=0)
            words(c, mid, y - 0.8, "ethene", colour=GOOD)
            words(c, d1.at[1][0], y - 0.95, "ethyl radical")
        else:
            words(c, d2.at[0][0] + 0.5, y - 0.8, "hydrogen")
            words(c, d2.at[2][0] + 0.7, y - 0.8, "ethyl radical")
            words(c, d1.at[2][0] + 0.5, y - 0.8, "a fresh ethane")
    arrow(c, [(12.72, 3.7), (13.05, 3.7), (13.05, 7.75), (2.6, 7.75), (2.6, 7.15)], "round")
    words(c, 8.2, 7.42, "back to step 1", colour=ROUND)
    c.rounded_rect(2.2, 0.45, 11.2, 1.45, 0.12, color="ink", width=0.9)
    c.text((6.7, 0.95), r"the sum of one turn: $\mathrm{C_2H_6 \;\to\; C_2H_4 + H_2}$", pos="center")
