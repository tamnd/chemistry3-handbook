"""F2, Chapter 9, fig:tlc-hood-and-chamber. The chamber and the wet plate stand in the hood."""

from _f2_03 import AIR, hood, person, stream
from _f2_09_plate import LIQUID, page, tint

from chb.figlib import WIDE, figure


@figure("f2-09-hood-and-chamber", size=(WIDE, 2.75), kind="apparatus",
        alt="A hood in section with a low sash. A person with glasses and gloves reaches in. Inside stand a small closed chamber and beside it a wet plate that leans on a rack. Lines with arrows show the air that goes from the room past them and up into the duct.")
def hood_and_chamber(c):
    page(c, WIDE, 2.75)
    at, s = (4.1, 0.6), 1.02
    hood(c, at, s, sash=1.7, duct=0.35)
    stream(c, at, s, sash=1.7)
    person(c, (at[0] - 1.35 * s, at[1] + 1.95 * s), s, reach=(2.02, -1.1))
    x, y = at[0] + 1.2 * s, at[1]
    c.path([(x - 0.27, y), (x + 0.27, y), (x + 0.27, y + 0.1), (x - 0.27, y + 0.1)], closed=True, fill=tint(LIQUID, 0.3), color=None)
    c.path([(x - 0.27, y + 0.75), (x - 0.27, y), (x + 0.27, y), (x + 0.27, y + 0.75)], width=1.0)
    c.path([(x - 0.34, y + 0.75), (x + 0.34, y + 0.75), (x + 0.34, y + 0.83), (x - 0.34, y + 0.83)], closed=True, fill="#DDE5EA", width=0.8)
    c.path([(x - 0.12, y + 0.03), (x + 0.1, y + 0.6), (x + 0.16, y + 0.57), (x - 0.06, y + 0.0)], closed=True, fill="white", width=0.7)
    z = at[0] + 1.95 * s
    c.path([(z, y), (z + 0.25, y + 0.55), (z + 0.31, y + 0.52), (z + 0.06, y - 0.0)], closed=True, fill="white", width=0.7)
    c.segment((z + 0.38, y), (z + 0.28, y + 0.5), width=1.0)
    for p, q, words in (((8.0, 4.9), (at[0] + 1.6 * s, 4.0), ("air goes up", "and out")), ((8.0, 3.0), (z + 0.3, y + 0.45), ("a wet plate", "dries here too")), ((8.0, 1.2), (x + 0.27, y + 0.3), ("the chamber,", "closed"))):
        c.segment((p[0] - 0.1, p[1]), q, color="muted", width=0.6)
        for i, w in enumerate(words):
            c.text((p[0], p[1] + 0.18 - 0.38 * i), w, pos="right", gap=0, size="footnotesize", color=AIR if words[0].startswith("air") else "ink")
