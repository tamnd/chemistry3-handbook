"""S13, Chapter 9, fig:mos-brass-gives-itself-away. The two lines of copper, and the four lines of brass."""

from _s13 import page
from _s13_09 import AMBER, STRONG, TEAL, WEAK
from _s13_lines import Scale

from chb.figlib import FULL, figure

COPPER, ZINC = (WEAK[29], STRONG[29]), (WEAK[30], STRONG[30])


@figure("s13-09-brass-gives-itself-away", size=(FULL, 2.3), kind="graph",
        alt="Two strips on one scale from 0.125 to 0.160 nanometres. Copper has a weak line at 0.1402 and a strong one at 0.1549. Brass has both of them, and two more: a weak one at 0.1306 and a strong one at 0.1445. Dashed lines join the two lines of copper in both strips. The other two have a question mark.")
def strips(c):
    page(c, FULL, 2.3)
    x0, x1 = 2.0, 2.54 * FULL - 0.4
    top, low = Scale(c, (x0, 4.05, x1, 5.05), 0.125, 0.16), Scale(c, (x0, 1.6, x1, 2.6), 0.125, 0.16)
    for scale, name in ((top, "copper"), (low, "brass")):
        a, b, d, e = scale.box
        c.polygon([(a, b), (d, b), (d, e), (a, e)], color="muted", width=0.8, fill="white")
        c.text((x0 - 0.25, (b + e) / 2), name, pos="left")
    for nm, w in zip(COPPER, (1.4, 3.2)):
        top.line(nm, f"{nm:.4f}", w, AMBER)
        low.line(nm, "", w, AMBER)
        c.segment((top(nm), 4.0), (top(nm), 2.65), color=AMBER, width=0.7, dash="dashed")
    for nm, w in zip(ZINC, (1.4, 3.2)):
        low.line(nm, "", w, TEAL)
        c.text((low(nm), 2.65), "whose?", pos="above", color=TEAL, gap=1)
    low.axis([0.13, 0.14, 0.15, 0.16], "wavelength", "nm", ["0.13", "0.14", "0.15", "0.16"])
