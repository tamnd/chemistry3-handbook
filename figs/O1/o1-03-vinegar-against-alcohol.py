"""O1, Chapter 3, fig:whe-two-valleys. The Gibbs energy to take the proton from ethanoic acid and from ethanol, to scale."""

import math

from _o1_03 import RIGHT, page, pka, words

from chb.figlib import FULL, figure

H = 3.0
UNIT = 8.314462618e-3 * 298.15 * math.log(10)
ACID, ALCOHOL = UNIT * pka("ethanoic acid"), UNIT * pka("ethanol")
assert abs(ALCOHOL - ACID - 63.8) < 0.15 and round(ACID) == 27 and round(ALCOHOL) == 91


@figure("o1-03-vinegar-against-alcohol", size=(FULL, H), kind="energy-profile",
        alt="Two steps upward from one level at zero. For ethanoic acid the ions CH3COO- and H3O+ lie at 27 kJ/mol. For ethanol the ions CH3CH2O- and H3O+ "
            "lie at 91 kJ/mol. A line with two heads marks the difference of 64 kJ/mol.")
def valleys(c):
    page(c, FULL, H)
    def up(e):
        return 1.35 + 0.056 * e
    c.path([(1.0, 0.9), (1.0, 7.2)], color="ink", width=0.9, arrow="->")
    for e in (0, 25, 50, 75, 100):
        c.segment((0.92, up(e)), (1.08, up(e)), color="ink", width=0.8)
        words(c, 0.82, up(e), f"${e}$", "ink", "left")
    words(c, 1.25, 7.15, r"$\Delta G^\circ$ in kJ/mol", "ink", "right")
    for x, e, below, above, colour in ((1.9, ACID, r"$\mathrm{CH_3COOH + H_2O}$", r"$\mathrm{CH_3COO^- + H_3O^+}$", RIGHT),
                                       (7.6, ALCOHOL, r"$\mathrm{CH_3CH_2OH + H_2O}$", r"$\mathrm{CH_3CH_2O^- + H_3O^+}$", "accent")):
        c.segment((x, up(0)), (x + 1.7, up(0)), color="ink", width=2.2)
        c.segment((x + 2.5, up(e)), (x + 4.2, up(e)), color=colour, width=2.2)
        c.segment((x + 1.7, up(0)), (x + 2.5, up(e)), color="muted", width=0.8, dash="dashed")
        words(c, x + 0.95, up(0) - 0.45, below)
        words(c, x + 3.35, up(e) + 0.4, above)
        words(c, x + 3.35, up(e) - 0.35, f"${e:.0f}$", colour)
    c.segment((6.2, up(ACID)), (12.9, up(ACID)), color="light", width=0.8, dash="dashed")
    c.path([(12.5, up(ACID)), (12.5, up(ALCOHOL))], color="ink", width=0.8, arrow="<->")
    words(c, 12.35, up(58), f"${ALCOHOL - ACID:.0f}$", "ink", "left")
