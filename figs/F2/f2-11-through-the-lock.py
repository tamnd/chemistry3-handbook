"""F2, Chapter 11, fig:air-lock. How a flask goes into a glove box: four pictures of a small room with two doors. An idea."""

from _f2_11 import STEEL, tint
from _f2_11_line import FILL, bulb

from chb.figlib import FULL, figure

AIR = tint("#C0392B", 0.78)
STEPS = [("in from the room", AIR, True, False), ("the air is out", FILL["vacuum"], False, False), ("nitrogen is in", FILL["gas"], False, False), ("on into the box", FILL["gas"], False, True)]


@figure("f2-11-through-the-lock", size=(FULL, 1.75), kind="drawing",
        alt="Four pictures of a small room between the outside on the right and the box on the left. 1: the outer door is open, the lock is full of air, and an open flask comes in. 2: both doors are closed and the lock is empty. "
            "3: both doors are closed and the lock is full of nitrogen. 4: the inner door is open, and the flask goes into the box.")
def lock(c):
    c.view(0, 13.4, 0, 4.42)
    for i, (words, fill, outer, inner) in enumerate(STEPS):
        x = 0.1 + 3.4 * i
        c.polygon([(x, 1.0), (x + 0.75, 1.0), (x + 0.75, 3.5), (x, 3.5)], fill=FILL["gas"], color=None)
        c.path([(x, 1.0), (x + 0.75, 1.0)], color="ink", width=1.0)
        c.path([(x, 3.5), (x + 0.75, 3.5)], color="ink", width=1.0)
        c.polygon([(x + 0.75, 1.5), (x + 2.4, 1.5), (x + 2.4, 3.0), (x + 0.75, 3.0)], fill=fill, color=None)
        c.path([(x + 0.75, 1.5), (x + 2.4, 1.5)], color="ink", width=1.2)
        c.path([(x + 0.75, 3.0), (x + 2.4, 3.0)], color="ink", width=1.2)
        c.segment((x + 0.75, 1.0), (x + 0.75, 1.5), color="ink", width=1.2)
        c.segment((x + 0.75, 3.0), (x + 0.75, 3.5), color="ink", width=1.2)
        for d, is_open in ((x + 0.75, inner), (x + 2.4, outer)):
            up = 1.4 if is_open else 0.0
            c.rounded_rect(d - 0.09, 1.45 + up, d + 0.09, 3.05 + up, 0.04, fill=tint(STEEL, 0.15), color="ink", width=0.8)
        fx = {0: x + 2.45, 3: x + 0.8}.get(i, x + 1.58)
        bulb(c, (fx, 2.0), 0.36, "vacuum" if i == 1 else "air" if i == 0 else "gas", stopper=False)
        if i in (0, 3):
            c.segment((fx - 0.5, 2.0), (fx - 1.05 if i == 0 else fx - 0.8, 2.0), color="ink", width=1.1, arrow="->")
        c.text((x + 0.02, 4.1), str(i + 1), pos="right", gap=0, color="mutedtext")
        c.text((x + 1.55, 0.5), r"\strut " + words, gap=0)
