"""E1, Chapter 1, fig:soa-twenty-seconds. Washing hands in five pictures, and the 20 seconds that go into the third."""

from _e1 import page
from _e1_01 import CREAM, STRUT, bead, foam, hand, stream, tap

from chb.figlib import FILL, FULL, figure

COLOURS = "real"


@figure("e1-01-twenty-seconds", size=(FULL, 1.95), kind="story",
        alt="Five pictures. A hand under a running tap. A hand with a bar of soap. Two hands with foam between them, with the words 20 seconds. A hand under the "
            "tap again. A hand on a towel.")
def twenty_seconds(c):
    page(c, FULL, 1.95)
    wide = (2.25, 2.25, 3.9, 2.25, 2.25)
    x0 = 0.1
    for k, (w, words) in enumerate(zip(wide, ("wet", "soap", "all sides", "rinse", "dry"), strict=True)):
        c.rounded_rect(x0, 0.75, x0 + w, 4.85, 0.12, color="#B45309" if k == 2 else "muted", width=1.6 if k == 2 else 0.8, fill="white", layer=FILL)
        x = x0 + w / 2
        if k in (0, 3):
            hand(c, (x - 0.1, 1.35), 0.95)
            stream(c, x - 0.3, 4.0, 2.3, 0.1)
            tap(c, (x - 0.3, 4.0), 0.62)
            for dx, y in ((-0.75, 2.7), (0.55, 2.2), (-0.7, 1.35)) if k == 0 else ((-0.75, 2.6), (0.6, 1.9), (0.5, 1.2)):
                bead(c, (x + dx, y), 0.09)
            if k == 3:
                foam(c, x - 0.45, x + 0.35, 1.0, 1.3, 0.11, 2)
        elif k == 1:
            hand(c, (x - 0.1, 1.35), 0.95)
            c.rounded_rect(x - 0.7, 2.05, x + 0.5, 2.75, 0.2, color="#A08A50", width=1.0, fill=CREAM)
        elif k == 2:
            hand(c, (x - 0.75, 1.3), 1.0, turn=-24)
            hand(c, (x + 0.75, 1.3), 1.0, m=-1, turn=-24)
            foam(c, x - 0.75, x + 0.75, 1.75, 2.75, 0.14, 3)
            c.text((x, 4.35), STRUT + "20 seconds", color="#B45309")
        else:
            c.rounded_rect(x - 0.95, 1.2, x + 0.95, 4.3, 0.08, color="#6B7280", width=0.9, fill="#E0E7EF")
            for y in (1.45, 1.6, 3.9, 4.05):
                c.segment((x - 0.95, y), (x + 0.95, y), color="#8AA0B8", width=0.9)
            hand(c, (x - 0.02, 1.85), 0.85)
        c.text((x, 0.35), STRUT + words)
        x0 += w + 0.09
