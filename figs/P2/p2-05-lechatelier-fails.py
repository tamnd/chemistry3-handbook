"""P2, Chapter 5, fig:far-lechatelier-fails. What five disturbances do to the quotient divided by K."""

import math

from _p2_05 import BACKWARD

from chb.figlib import FULL, figure


def ammonia(n, h, a):
    """The quotient of N2 + 3 H2 <=> 2 NH3 from amounts, at constant pressure (the pressure is left out)."""
    return a ** 2 * (n + h + a) ** 2 / (n * h ** 3)


NITROGEN = ammonia(7, 2, 2) / ammonia(6, 2, 2)
assert f"{NITROGEN:.3f}" == "1.037" and ammonia(2, 6, 2) / ammonia(1, 6, 2) < 1
ROWS = (("brown gas, half the volume", 2.0), ("brown gas and argon, same volume", 1.0), ("brown gas and argon, volume doubled", 0.5),
        ("lime kiln, more limestone", 1.0), ("6 N₂, 2 H₂, 2 NH₃ and 1 N₂ more, same pressure".replace("₂", "$_2$").replace("₃", "$_3$"), NITROGEN))


@figure("p2-05-lechatelier-fails", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Five bars on a scale of the quotient divided by K, from one half to 2. Half the volume for the brown gas: 2, runs left. "
            "Argon at the same volume: 1, stays. Argon with the volume doubled: one half, runs right. More limestone: 1, stays. One "
            "mole of nitrogen more in a mixture rich in nitrogen: 1.04, runs left.")
def lechatelier_fails(c):
    c.view(-4.55, 2.15, -0.75, 5.35)
    for v in (0.5, 1, 2):
        x = math.log2(v)
        c.segment((x, 0), (x, 5), color="muted", width=1.0 if v == 1 else 0.5)
        c.label((x, 0), f"{v:g}", pos="below", gap=5)
    c.label((1.25, 0), r"Q_\mathrm{r}/K", pos="below right", gap=5)
    for i, (words, q) in enumerate(ROWS):
        y, x = 4.5 - i, math.log2(q)
        c.text((-1.15, y), words, pos="left", gap=0)
        if x:
            c.segment((0, y), (x, y), color="accent" if x < 0 else BACKWARD, width=6)
        else:
            c.point((0, y), r=2.8)
        c.text((1.12, y), "stays" if not x else "runs right" if x < 0 else f"runs left{' (1.04)' if x < 0.5 else ''}", pos="right", gap=0,
               color="ink" if not x else "accent" if x < 0 else BACKWARD)
