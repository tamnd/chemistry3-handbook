"""F4, Chapter 2, fig:sym-condensed. CH3CH(OH)CH3 read from left to right, each group on its place in the drawing."""

from _f4_signs import COUNT, MARK, PLUS, STRUT, page, tag, tint

from chb.figlib import FULL, elements, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"
MOL = molecules.structure("structures/propan-2-ol.yaml")
assert ch.atoms_of("CH3CH(OH)CH3") == ch.atoms_of(MOL.formula) == {"C": 3, "H": 8, "O": 1}
B = 0.85


@figure("f4-02-condensed-to-drawing", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="On the left the line CH3CH(OH)CH3, cut into four parts: CH3, CH, OH in brackets, and CH3. On the right the drawing of the "
            "molecule: three carbons in a row, three hydrogens at each end, one at the middle carbon, and the OH hangs on the middle carbon.")
def condensed_to_drawing(c):
    page(c, FULL, 2.2)
    x = 0.35
    for tex, w, colour in ((r"\mathrm{CH_3}", 1.2, PLUS), (r"\mathrm{CH}", 0.95, MARK), (r"\mathrm{(OH)}", 1.25, COUNT), (r"\mathrm{CH_3}", 1.2, PLUS)):
        x = tag(c, x, 2.35, tex, w, colour, math=True, h=0.72)
    c.text((2.65, 1.75), STRUT + "in brackets: it hangs on", color=COUNT)
    c.text((2.65, 1.3), STRUT + "the carbon in front of it", color=COUNT)
    c.arrow((5.4, 2.71), (6.5, 2.71), color="muted", width=1.6)
    y0, xs = 2.3, (8.2, 10.0, 11.8)
    for x0, colour in zip(xs, (PLUS, MARK, PLUS), strict=True):
        left, right = (0.62 + 0.45 * (x0 == xs[0]), 0.62 + 0.45 * (x0 == xs[2]))
        c.rounded_rect(x0 - left, y0 - 1.25, x0 + right, y0 + (0.38 if colour == MARK else 1.25), 0.15, fill=tint(colour, 0.86), color=None)
    c.rounded_rect(xs[1] - 0.62, y0 + 0.5, xs[1] + 0.95, y0 + 2.75, 0.15, fill=tint(COUNT, 0.86), color=None)
    at = {"C1": (xs[0], y0), "C2": (xs[1], y0), "C3": (xs[2], y0), "O": (xs[1], y0 + 1.1)}
    at |= {"a1": (xs[0], y0 + B), "a2": (xs[0], y0 - B), "a3": (xs[0] - B, y0), "b1": (xs[1], y0 - B), "h": (xs[1], y0 + 1.1 + B)}
    at |= {"d1": (xs[2], y0 + B), "d2": (xs[2], y0 - B), "d3": (xs[2] + B, y0)}
    n = 0
    for a, b in (("C1", "C2"), ("C2", "C3"), ("C2", "O"), ("O", "h"), ("C1", "a1"), ("C1", "a2"), ("C1", "a3"), ("C2", "b1"),
                 ("C3", "d1"), ("C3", "d2"), ("C3", "d3")):
        (p, q), (u, v) = at[a], at[b]
        s = 0.24 / ((u - p) ** 2 + (v - q) ** 2) ** 0.5
        c.segment((p + s * (u - p), q + s * (v - q)), (u - s * (u - p), v - s * (v - q)), width=1.2)
        n += 1
    assert n == len(at) - 1 == 11
    for name, p in at.items():
        sign = "C" if name[0] == "C" else "O" if name == "O" else "H"
        c.label(p, rf"\mathrm{{{sign}}}", pos="center", color=elements.word_colour(sign) if sign == "O" else "ink")
