"""B3, Chapter 4, fig:rpl-why-three-prime. A wrong letter is cut off at the 3' end, and in an imaginary machine at the 5' end. In the second one the end loses the row of phosphates that would drive the next step."""

from _b3 import RIGHT, WRONG, cross, hook, page, tint
from _b3_01 import panel, scissors, words
from _b3_strand import strand
from chb.figlib import FULL, figure

P = "#C2410C"


def row(c, x, y, n):
    """n phosphates in a row that begin at the left of x."""
    for k in range(n):
        c.circle((x + 0.27 * k, y), 0.125, fill=tint(P, 0.6), color=P, width=0.9)


@figure("b3-04-why-only-three-prime", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two rows. Above, a strand with its 3 prime end at the right loses a wrong letter. The end has an OH group, and the next letter brings three phosphates. Below, a strand with its 5 prime end at the right has the three phosphates at its last letter. When this letter is cut off they go with it, and the next letter finds no phosphates.")
def why_only(c):
    page(c, FULL, 2.6)
    for j, (five, ink) in enumerate((("left", RIGHT), ("right", WRONG))):
        y = 4.45 - 3.27 * j
        panel(c, 0.1, y - 1.05, 13.4, y + 2.02, ink, 0.965)
        words(c, 0.35, y + 1.62, ("growing at 3′, as it is" if j == 0 else "growing at 5′, only in our head").replace("′", r"\textquotesingle{}"), "right")
        xs = strand(c, 1.2, y, "GATC", five=five, ends=False)
        c.rounded_rect(xs[-1] - 0.32, y - 0.28, xs[-1] + 0.32, y + 0.95, 0.08, color=WRONG, width=1.6)
        scissors(c, xs[-1] - 0.35, y - 0.12, 0.5, 90, WRONG)
        words(c, 0.35, y - 0.72, "a wrong letter", "right", colour="mutedtext")
        if j:
            row(c, xs[-1] + 0.35, y, 3)
        else:
            words(c, xs[-1] + 0.25, y, "OH", "right")
        c.arrow((4.6, y + 0.6), (5.5, y + 0.6), color="ink", width=1.4)
        ys = strand(c, 6.4, y, "GAT", five=five, ends=False)
        if j == 0:
            words(c, ys[-1] + 0.25, y, "OH", "right")
        zs = strand(c, 10.6, y, "A", five=five, ends=False)
        if j == 0:
            row(c, zs[0] - 0.35 - 0.54, y, 3)
        else:
            words(c, zs[0] - 0.25, y, "OH", "left")
            row(c, zs[0] + 0.35, y, 3)
        c.arrow((9.2, y + 1.6), (8.4, y + 1.6), color="mutedtext", width=1.1)
        words(c, 9.35, y + 1.6, "the next letter", "right", colour="mutedtext")
        words(c, 8.6, y - 0.72, "ready: the letter brings its push" if j == 0 else "stuck: the push has gone with the wrong letter")
        (hook if j == 0 else cross)(c, 12.7, y + 0.6, 0.3 if j == 0 else 0.24)
