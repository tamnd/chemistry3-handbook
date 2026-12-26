"""O3, Chapter 11, fig:ipr-misconception-stage. A stage with an empty crowd, and people who hold the two ends."""

from _o3_11 import OUT, POOR, RICH, STRUT, UNDER, frame, page, person, stretched, tint
from chb.figlib import FULL, figure


@figure("o3-11-misconception-solvent-is-a-place", size=(FULL, 2.35), kind="drawing",
        alt="Two frames. On the left a stage with curtains, and on it a molecule that opens, with nobody near. On the right the same molecule opens, and small people on both sides hold its plus end and its minus end.")
def views(c):
    page(c, FULL, 2.35)
    frame(c, 0.2, 0.4, 6.5, 5.0, "a place")
    frame(c, 6.95, 0.4, 13.26, 5.0, "a partner")
    for s, x in ((1, 0.2), (-1, 6.5)):
        c.path([(x, 5.0), (x + s * 1.0, 5.0), (x + s * 0.75, 3.6), (x + s * 0.95, 2.4), (x + s * 0.55, 1.4), (x, 1.4)], closed=True, color=RICH, width=0.8, fill=tint(RICH, 0.82), layer=UNDER)
    c.segment((0.2, 1.4), (6.5, 1.4), color="ink", width=1.0)
    stretched(c, 3.35, 2.7, 0.95, 0.42)
    c.text((3.35, 0.85), STRUT + "Nobody takes part.")
    stretched(c, 10.1, 2.7, 0.95, 0.42)
    for dx, h in ((-2.55, 1.35), (-1.95, 1.2), (1.95, 1.2), (2.55, 1.35)):
        person(c, 10.1 + dx, 1.75, h, POOR if dx < 0 else OUT)
        c.segment((10.1 + dx * 0.98, 1.75 + 0.55 * h), (10.1 + (1.35 if dx > 0 else -1.35), 2.7 - 0.12 * (abs(dx) - 1)), color=POOR if dx < 0 else OUT, width=1.6)
    c.text((10.1, 0.85), STRUT + "The solvent holds both ends.")
