"""B2, Chapter 4, fig:nad-ring. The working ring, empty and full."""

from _b2_04 import ELECTRON, mol, np, page, rest, say
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-04-nad-ring", size=(FULL, H), kind="structure",
        alt="Two rings side by side, each with R on the nitrogen atom at the bottom and a group C=O with NH2 at the left. Left, NAD plus: a plus at "
            "the nitrogen atom, three double bonds, and one hydrogen at the carbon atom at the top. Right, NADH: no charge, two double bonds, and "
            "two hydrogen atoms at the carbon atom at the top, one of them blue. An arrow with a hydride leads from left to right.")
def draw(c):
    page(c, FULL, H)
    for name, x, words in (("1-methylnicotinamide", 3.4, r"$\mathrm{NAD^+}$, empty"), ("1-methyl-1-4-dihydronicotinamide", 10.1, "NADH, full")):
        d = mol(c, name, x, 3.65, 0.9, h=(5,))
        rest(c, d, 1)
        top = np.asarray(d.atom(5))
        c.circle(tuple(top), 0.2, color=ELECTRON, width=1.3)
        if name.endswith("dihydronicotinamide"):
            hs = [np.asarray(p) for p in d.at if 0.3 < p[1] - top[1]]
            h = max(hs, key=lambda p: p[0])
            c.segment(tuple(top), tuple(top + 0.75 * (h - top)), color=ELECTRON, width=2.8)
        say(c, x + 0.35, 0.5, words)
    c.arrow((5.9, 3.6), (7.5, 3.6), width=1.2)
    say(c, 6.7, 4.0, r"$\mathrm{H^-}$", color=ELECTRON)
    say(c, 6.7, 3.2, "a hydride", color="mutedtext")
