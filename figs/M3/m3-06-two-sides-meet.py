"""M3, Chapter 6, fig:jnc-two-sides. A junction in five steps, with few particles: carriers cross, vanish in pairs and leave ions behind.

Every column has one foreign atom, a donor on the left and an acceptor on the right. After k pairs the k columns next to the border are empty.
"""

from _m3_06 import (
    BACK,
    ELECTRON,
    FULL,
    HOLE,
    MAIN,
    MARK,
    N_SIDE,
    P_SIDE,
    dot,
    figure,
    ion,
    page,
    say,
)

COLUMNS, STEPS = 7, (0, 1, 2, 3, 3)


@figure("m3-06-two-sides-meet", size=(FULL, 3.55), kind="particles",
        alt="Five rows show the same crystal with seven columns on each side of a border. At the start each left column has a plus in a square and a blue dot, each right column a minus in a "
            "square and a ring. From row to row the dots and rings next to the border vanish in pairs. In the last two rows three columns on each side have only squares: plus on the left, "
            "minus on the right.")
def meet(c):
    page(c, FULL, 3.55)
    x0, w, h = 3.9, 0.62, 1.25
    mid = x0 + COLUMNS * w
    x1 = x0 + 2 * COLUMNS * w
    say(c, (x0 + mid) / 2, 8.75, "n-type")
    say(c, (x1 + mid) / 2, 8.75, "p-type")
    for row, gone in enumerate(STEPS):
        y = 7.1 - 1.68 * row
        c.polygon([(x0, y), (mid, y), (mid, y + h), (x0, y + h)], color=None, fill=N_SIDE, layer=BACK)
        c.polygon([(mid, y), (x1, y), (x1, y + h), (mid, y + h)], color=None, fill=P_SIDE, layer=BACK)
        if gone:
            c.polygon([(mid - gone * w, y), (mid + gone * w, y), (mid + gone * w, y + h), (mid - gone * w, y + h)], color=None, fill="white", layer=BACK)
        c.polygon([(x0, y), (x1, y), (x1, y + h), (x0, y + h)], color="ink", width=0.8, fill=None, layer=MAIN)
        c.segment((mid, y - 0.12), (mid, y + h + 0.12), color="ink", width=1.3, layer=MARK)
        for i in range(COLUMNS):
            high = 0.12 * (i % 2)
            left, right = mid - (i + 0.5) * w, mid + (i + 0.5) * w
            ion(c, left, y + 0.3 + high, 1)
            ion(c, right, y + 0.3 + high, -1)
            if i >= gone:
                dot(c, left, y + 0.82 + high, ELECTRON, r=0.12)
                dot(c, right, y + 0.82 + high, HOLE, r=0.12)
        say(c, 0.25, y + h / 2 + 0.2, f"{row + 1}.", pos="right")
        head, tail = {0: ("at the", "start"), 1: ("one pair", "is gone"), 2: ("two pairs", "are gone"), 3: ("three pairs", "are gone"), 4: ("the push back", "is as strong")}[row]
        say(c, 0.75, y + h / 2 + 0.2, head, tail, pos="right")
