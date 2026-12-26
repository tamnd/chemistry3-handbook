"""B3, Chapter 5, fig:dmg-check-methyl-c. C and 5-methyl-C as flat rings."""

from _b3 import page, tint
from _b3_05 import frame, letter, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-check-methyl-c", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Two flat rings, each on its sugar. The left one is the letter C with its NH2 group at carbon 4. The right one is the same with a CH3 group at carbon 5.")
def check_methyl_c(c):
    page(c, FULL, 2.0)
    for x, n, name in ((4.6, "C", "C"), (11.0, "M", "C with a methyl group")):
        m = letter(n, frame((x, 2.45), 0.6))
        m.draw(c, fill=tint(FILL["C"], 0.85), sugar=True, hot={"C7", ("C5", "C7")} if n == "M" else ())
        for a, d in (("C4", (-0.24, -0.2)), ("C5", (0.12, -0.3))):
            words(c, m.at[a][0] + d[0], m.at[a][1] + d[1], a[1], colour="mutedtext")
        words(c, x - 1.6, 0.4, name)
