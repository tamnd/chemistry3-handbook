"""S14, Chapter 2, fig:giv-ions-with-more-atoms. Six groups of atoms with one charge for the whole group."""

import math

from _s14_02 import MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

GROUPS = (("nitrate", "NO_3^{-}", "N", ("O",) * 3, False), ("carbonate", "CO_3^{2-}", "C", ("O",) * 3, False), ("sulfate", "SO_4^{2-}", "S", ("O",) * 4, False),
          ("phosphate", "PO_4^{3-}", "P", ("O",) * 4, False), ("hydroxide", "OH^{-}", "O", ("H",), False), ("ammonium", "NH_4^{+}", "N", ("H",) * 4, True))
BALL = {"O": "#E5E7EB", "H": "white", "N": "#CBD5E1", "C": "#9CA3AF", "S": "#FDE68A", "P": "#FCD9B6"}


@figure("s14-02-ions-with-more-atoms", size=(FULL, 1.62), kind="particles",
        alt="Six cards. Each has a small group of balls and the formula with the charge: nitrate with one minus, carbonate and sulfate with 2 minus, phosphate with 3 minus, "
            "hydroxide with one minus, and ammonium with one plus.")
def ions_with_more_atoms(c):
    page(c, FULL, 1.62)
    w = 2.08
    for k, (name, formula, middle, others, plus) in enumerate(GROUPS):
        x, colour = 0.12 + 2.226 * k, PLUS if plus else MINUS
        c.rounded_rect(x, 0.75, x + w, 4.0, 0.12, color=colour, width=1.1, fill=tint(colour, 0.93))
        m, y = x + w / 2, 2.95
        big, small = (0.36, 0.33) if others[0] == "O" else (0.36, 0.24)
        d = 0.56 if others[0] == "O" else 0.5
        at = [(m + d * math.cos(math.radians(90 + 360 * j / len(others))), y + d * math.sin(math.radians(90 + 360 * j / len(others)))) for j in range(len(others))]
        for p, s in zip(at, others, strict=True):
            c.circle(p, small, fill=BALL[s], color="ink", width=0.7)
            c.label(p, rf"\mathrm{{{s}}}", pos="center", size="scriptsize")
        c.circle((m, y), 0.29, fill=BALL[middle], color="ink", width=0.7)
        c.label((m, y), rf"\mathrm{{{middle}}}", pos="center", size="scriptsize")
        c.label((m, 1.3), rf"\mathrm{{{formula}}}", pos="center", color=colour)
        c.text((m, 0.35), STRUT + name, color=MARK)
