"""P2, Chapter 4, fig:why-diamond-ledger. Diamond lies above graphite, and nobody has said how high the wall is."""

from _p2_04 import STONE, gibbs

from chb.figlib import BACK, WIDE, figure, tint

DH, TDS, DG = gibbs(STONE)
assert f"{DG:.2f}" == "-2.90"


@figure("p2-04-diamond-ledger", size=(WIDE, 2.5), kind="energy-profile", aspect="equal",
        alt="Two levels with a wall between them. Diamond is on the left, 2.90 kilojoules for each mole above graphite on the "
            "right. The top of the wall is torn off and has a question mark.")
def diamond_ledger(c):
    k = 0.42
    hi, lo = -DG * k, 0.0
    grey = tint("muted", 0.72)
    c.polygon([(0, -0.5), (3.4, -0.5), (3.4, hi), (0, hi)], fill=tint("accent", 0.75), color=None, layer=BACK)
    c.polygon([(5.0, -0.5), (8.4, -0.5), (8.4, lo), (5.0, lo)], fill=tint("accent", 0.75), color=None, layer=BACK)
    top = [(5.0, 3.35), (4.75, 3.6), (4.45, 3.3), (4.15, 3.62), (3.85, 3.32), (3.6, 3.58), (3.4, 3.4)]
    c.polygon([(3.4, -0.5), (5.0, -0.5), *top], fill=grey, color=None, layer=BACK)
    c.segment((3.4, hi), (3.4, 3.4), color="muted", width=0.9)
    c.segment((5.0, lo), (5.0, 3.35), color="muted", width=0.9)
    c.segment((0, hi), (3.4, hi), width=1.8)
    c.segment((5.0, lo), (8.4, lo), width=1.8)
    c.text((4.2, 1.9), "?")
    c.text((1.7, hi + 0.3), "diamond")
    c.text((6.4, lo + 0.3), "graphite")
    c.segment((5.0, hi), (8.4, hi), color="muted", width=0.6, dash="dashed")
    c.arrow((7.7, hi), (7.7, lo + 0.06), color="accent", width=1.2)
    c.text((7.85, hi / 2), "−2.90 kJ/mol", pos="right", gap=0, color="accent")
