"""P2, Chapter 4, fig:why-four-particles. All 16 arrangements of four numbered particles in two halves, one column for
each split."""

from itertools import combinations

import _p2_04  # noqa: F401  (the checks of the numbers)

from chb.figlib import FULL, figure, tint

W, H, DX, DY = 2.5, 1.0, 3.1, 1.22
SPOTS = {1: (0.32, 0.72), 2: (0.93, 0.72), 3: (0.32, 0.28), 4: (0.93, 0.28)}      # in a half of 1.25 by 1


@figure("p2-04-four-particles-two-halves", size=(FULL, 3.0), kind="particles",
        alt="Five columns of boxes, each box cut into a left and a right half with four numbered particles. With 4, 3, 2, "
            "1 and 0 particles on the left there are 1, 4, 6, 4 and 1 boxes.")
def four_particles(c):
    total = 0
    for col, left in enumerate((4, 3, 2, 1, 0)):
        boxes = list(combinations((1, 2, 3, 4), left))
        total += len(boxes)
        x = col * DX
        for k, chosen in enumerate(boxes):
            y = k * DY
            c.path([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], closed=True, width=0.8,
                   fill=tint("accent", 0.9) if left == 2 else "white")
            c.segment((x + W / 2, y), (x + W / 2, y + H), color="muted", width=0.6)
            for n, (px, py) in SPOTS.items():
                p = (x + px + (0 if n in chosen else W / 2), y + py)
                c.circle(p, 0.19, color="ink", fill=tint("accent", 0.35) if n in chosen else "white", width=0.7)
                c.text(p, str(n), pos="center", size="tiny")
        c.text((x + W / 2, -0.4), f"{left} and {4 - left}", pos="center")
        c.label((x + W / 2, -1.15), f"W = {len(boxes)}", pos="center")
    assert total == 16
    c.text((-0.3, -0.4), "left and right", pos="left", color="muted")
