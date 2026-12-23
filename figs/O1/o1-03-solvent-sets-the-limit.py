"""O1, Chapter 3, fig:whe-solvent. The two limits of water, with acids and bases that lie outside them."""

from _o1_03 import RICH, POOR, page, tint, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

P = lambda n: PKA[n][0]
assert P("oxonium") == 0 and P("water") == 14


@figure("o1-03-solvent-sets-the-limit", size=(FULL, 2.2), kind="drawing",
        alt="A pKa scale from -10 to 38. The part between 0 and 14 is a tank of water. On its left stands HCl at -7 with an arrow to H3O+ at 0. On its right stand "
            "the base ethoxide at 15.9 and the amide ion at 35, with arrows to OH- at 14. In the tank stand ethanoic acid at 4.76 and ammonia at 9.25.")
def limits(c):
    page(c, FULL, 2.2)
    def at(v):
        return 0.5 + (v + 10) * 0.255
    y0 = 1.0
    c.polygon([(at(0), y0), (at(14), y0), (at(14), 4.6), (at(0), 4.6)], fill=tint("#0F6868", 0.82), color=None)
    for v in (0, 14):
        c.segment((at(v), y0), (at(v), 4.9), color="ink", width=1.3)
    c.path([(at(-10), y0), (at(38), y0)], color="ink", width=0.9)
    for v in (-10, 0, 10, 20, 30):
        c.segment((at(v), y0), (at(v), y0 - 0.12), color="ink", width=0.8)
        words(c, at(v), y0 - 0.4, f"${v}$", "mutedtext")
    words(c, at(38), y0 - 0.4, r"$\mathrm{p}K_\mathrm{a}$", "ink", "left")
    words(c, at(7), 5.2, "water")
    words(c, at(0) + 0.1, 4.2, r"$\mathrm{H_3O^+}$", POOR, "right")
    words(c, at(14) - 0.1, 4.2, r"$\mathrm{OH^-}$", RICH, "left")
    for n, f in (("ethanoic acid", r"$\mathrm{CH_3COOH}$"), ("ammonium", r"$\mathrm{NH_3}$")):
        c.circle((at(P(n)), y0), 0.1, fill="ink", color="white", width=0.6)
        words(c, at(P(n)) + (0.1 if n == "ammonium" else 0), y0 + 0.45 + (0.55 if n == "ammonium" else 0), f)
    for v, f, y, col, end in ((P("hydrogen chloride"), r"$\mathrm{HCl}$", 3.3, POOR, 0), (P("ammonia"), r"$\mathrm{NH_2^-}$", 3.3, RICH, 14),
                              (P("ethanol"), r"$\mathrm{CH_3CH_2O^-}$", 2.1, RICH, 14)):
        c.segment((at(v), y0), (at(v), y - 0.3), color="light", width=0.8)
        c.circle((at(v), y0), 0.1, fill=col, color="white", width=0.6)
        near = v < 20 and end == 14
        words(c, at(v) + (0.1 if near else 0), y, f, col, "right" if near else "center")
        if not near:
            s = 1 if end > v else -1
            c.path([(at(v) + 0.45 * s, y), (at(end) - 0.1 * s, y)], color=col, width=1.2, arrow="->")
    words(c, at(24.5), 3.75, "takes a proton from water", "ink")
    words(c, at(-5.4), 3.75, "gives it to water", "ink")
