"""F3, Chapter 10, fig:odd-lab-years. The same twenty simulated coins against the year that is on them."""

from _f3_10 import FAR, READ, tint
from _f3_10_lab import COINS

from chb.figlib import FULL, figure


@figure("f3-10-lab-years", size=(FULL, 2.3), kind="graph", aspect="auto",
        alt="Mass of a coin in grams against its year, from 1965 to 2025. Three dots before 1982 lie near 3.1 grams. Seventeen dots after 1982 lie "
            "near 2.5 grams. A dashed line stands at 1982. There is no slope on either side, only a step.")
def years(c):
    c.polygon([(1965, 2.2), (1982, 2.2), (1982, 3.3), (1965, 3.3)], fill=tint(FAR, 0.9), color=tint(FAR, 0.9), width=0.2)
    c.segment((1965, 2.2), (2025, 2.2), width=0.6)
    c.segment((1965, 2.2), (1965, 3.3), width=0.6)
    for t in range(1970, 2026, 10):
        c.tick((t, 2.2))
        c.label((t, 2.2), str(t), pos="below", size="footnotesize", tick=True)
    for v in (2.2, 2.4, 2.6, 2.8, 3.0, 3.2):
        c.tick((1965, v), direction=(1, 0))
        c.label((1965, v), f"{v:.1f}", pos="left", size="footnotesize", tick=True)
    c.segment((1982, 2.2), (1982, 3.3), color="muted", width=0.8, dash="dashed")
    c.text((1982, 3.18), "1982", pos="right", color="muted", gap=4)
    for y, m in COINS:
        c.point((y, m), color=FAR if y < 1982 else READ, r=2.8)
    c.text((1960.5, 3.45), "mass, in g", pos="right", gap=0)
    c.text((1995, 1.87), "year on the coin", pos="center", gap=0)
