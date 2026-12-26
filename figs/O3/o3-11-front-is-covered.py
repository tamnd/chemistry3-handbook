"""O3, Chapter 11, fig:ipr-front-is-covered. A flat cation seen from its edge, the anion at the front, water at the back."""

from _o3_11 import (
    GREY,
    LEFT_OVER,
    OUT,
    POOR,
    STRUT,
    UNDER,
    ion,
    math,
    np,
    page,
    tint,
    water,
)
from chb.figlib import FULL, figure


@figure("o3-11-front-is-covered", size=(FULL, 2.25), kind="drawing",
        alt="A flat cation seen from the side, as a thin upright disc with three groups. On its left the anion X stands close to it and closes this side. On its right a water molecule has a free way in, marked by an arrow. An arrow from the left ends at the anion.")
def views(c):
    page(c, FULL, 2.25)
    x, y = 6.7, 2.85
    c.path([(x + 0.42 * math.cos(u), y + 1.75 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 60)], closed=True, color=POOR, width=1.0, fill=tint(POOR, 0.88), layer=UNDER)
    for a in (90, 215, 325):
        q = (x + 0.38 * math.cos(math.radians(a)), y + 1.4 * math.sin(math.radians(a)))
        c.segment((x, y), q, color="ink", width=1.5)
        c.circle(q, 0.26, fill=tint(GREY, 0.7), color=GREY, width=0.8)
    ion(c, x, y, "C^{+}", 1, 0.36)
    ion(c, x - 1.45, y, "X^{-}", -1, 0.62)
    water(c, x + 3.3, y, 0, 0.32)
    c.arrow((x + 2.75, y), (x + 0.65, y), color=LEFT_OVER, width=1.8)
    c.text((x + 1.8, y + 0.4), STRUT + "open", color=LEFT_OVER)
    water(c, x - 4.7, y, 180, 0.32)
    c.arrow((x - 4.15, y), (x - 2.3, y), color=OUT, width=1.8)
    c.text((x - 3.2, y + 0.4), STRUT + "covered", color=OUT)
    c.text((x - 3.2, 5.2), STRUT + "front")
    c.text((x + 3.2, 5.2), STRUT + "back")
    c.text((x, 5.2), STRUT + "flat cation")
    c.text((x, 0.4), STRUT + "The first partner comes a little more often from the back.", color="mutedtext")
