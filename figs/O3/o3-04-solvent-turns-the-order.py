"""O3, Chapter 4, fig:sup-turns. Methoxide and the anion of tert-butanol in three places, each measured from its own alcohol."""

from _o3_04 import DMSO, GAS, GREY, IN, OUT, UNIT, WATER, page, pka, words

from chb.figlib import FULL, figure

H = 3.05
GAS_GAP = 26                                               # kJ/mol, DeTuri and Ervin 1999, both alcohols in one paper


@figure("o3-04-solvent-turns-the-order", size=(FULL, H), kind="graph",
        alt="Three columns. In the gas methoxide lies 26 kJ/mol above the anion of tert-butanol. In DMSO it lies 18 below, in water 21 below. The dashed ways from the gas to a "
            "liquid are cut, because they are much longer than the picture.")
def turned(c):
    page(c, FULL, H)
    s, big, low = 0.055, 5.1, 2.6
    gaps = {p: UNIT * (pka("tert-butanol", p) - pka("methanol", p)) for p in ("dmso", "water")}
    places = ((3.5, "in the gas", GAS, big, big + GAS_GAP * s, f"{GAS_GAP}"),
              (7.0, "in DMSO", DMSO, low, low - gaps["dmso"] * s, f"{gaps['dmso']:.0f}"), (10.5, "in water", WATER, low, low - gaps["water"] * s, f"{gaps['water']:.0f}"))
    for x, t, ink, yb, ym, gap in places:
        words(c, x, 0.4, t, ink)
        c.segment((x - 0.75, yb), (x + 0.75, yb), color=OUT, width=2.0)
        c.segment((x - 0.75, ym), (x + 0.75, ym), color=IN, width=2.0)
        c.arrow((x, ym), (x, yb), both=True, color="ink", width=0.8)
        words(c, x + 0.12, (yb + ym) / 2, gap, pos="right")
    for y, yy, ink in ((big, low, OUT), (big + GAS_GAP * s, low - gaps["dmso"] * s, IN)):
        a, b = (4.3, y), (6.2, yy)
        c.segment(a, b, color=ink, width=0.9, dash="dashed")
        m = (0.74 * a[0] + 0.26 * b[0], 0.74 * a[1] + 0.26 * b[1])
        c.circle(m, 0.19, fill="white", color=None)
        for d in (-0.07, 0.07):
            c.segment((m[0] - 0.2, m[1] - 0.06 + d), (m[0] + 0.2, m[1] + 0.06 + d), color=ink, width=0.9)
    for y, yy, ink in ((low, low, OUT), (low - gaps["dmso"] * s, low - gaps["water"] * s, IN)):
        c.segment((7.8, y), (9.7, yy), color=ink, width=0.7, dash="dashed")
    words(c, 2.6, big + GAS_GAP * s, "methoxide", IN, "left")
    words(c, 2.6, big + 0.22, "anion of", OUT, "left")
    words(c, 2.6, big - 0.22, r"\textit{tert}-butanol", OUT, "left")
    words(c, 11.45, low, "the big one", OUT, "right")
    words(c, 11.45, low - gaps["water"] * s, "the small one", IN, "right")
    words(c, 9.6, 6.9, "all gaps in kJ/mol", GREY)
