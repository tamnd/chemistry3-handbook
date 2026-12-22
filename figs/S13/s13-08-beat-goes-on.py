"""S13, Chapter 8, fig:men-beat-goes-on. The staircase again, from sodium to calcium."""

from _s13 import page
from _s13_08 import CHLORIDE, LINE, f, mass, pile

from chb.figlib import FULL, figure

COUNT = (1, 2, 3, 4, 3, 2, 1, 1, 2)


@figure("s13-08-beat-goes-on", size=(FULL, 2.4), kind="graph",
        alt="Nine columns of green balls, one ball for each chlorine atom. From sodium to chlorine they have 1, 2, 3, 4, 3, 2 and 1 balls. Then "
            "potassium has 1 and calcium 2. After calcium stands a question mark. Under the columns stand the formulas and the masses "
            "from 23 to 40.")
def beat(c):
    page(c, FULL, 2.4)
    c.text((0.1, 1.45), "chloride", pos="right", gap=0, size="footnotesize")
    c.text((0.1, 0.45), "mass in 1869", pos="right", gap=0, size="footnotesize")
    c.segment((2.3, 1.95), (13.3, 1.95), color="ink", width=0.8)
    for k, (s, n) in enumerate(zip(LINE[7:], COUNT, strict=True)):
        x = 2.85 + 1.13 * k
        top = pile(c, x, 2.0, n, r=0.42)
        c.label((x, top), str(n), pos="above", gap=3)
        c.label((x, 1.45), f(CHLORIDE[s]), pos="center", size="footnotesize")
        c.label((x, 0.45), mass(s), pos="center", size="footnotesize")
    c.segment((2.85 + 1.13 * 6.5, 2.05), (2.85 + 1.13 * 6.5, 5.6), color="muted", width=0.8, dash="dashed")
    c.label((12.95, 2.5), "?", pos="center", size="large", color="muted")
    c.arrow((2.4, 0.97), (13.2, 0.97), color="muted", width=0.8)
