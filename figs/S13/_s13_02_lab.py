"""The board of the home lab of S13, Chapter 2, from above: twenty rolls against three shapes, computed. The ball touches when
its middle comes nearer to the shape than its own half width, and leaves as light leaves a mirror."""

import math

BOARD, BALL, MARKS = 60.0, 2.0, 20                      # cm, cm, number of marks at equal distances
STARTS = [BOARD / MARKS * (k + 0.5) for k in range(MARKS)]


def box_way(x, middle, width, front):
    """A shape with a flat front: the ball comes straight back."""
    if abs(x - middle) >= (width + BALL) / 2:
        return [(x, 0), (x, BOARD)]
    return [(x, 0), (x, front - BALL / 2), (x + 0.6, 0)]


def round_way(x, middle, width, centre):
    """A round shape: the ball leaves to the side, the more the farther from the middle it touches."""
    r = (width + BALL) / 2
    p = (x - middle) / r
    if abs(p) >= 1:
        return [(x, 0), (x, BOARD)]
    y = centre - r * math.sqrt(1 - p * p)
    turn = math.pi - 2 * math.asin(abs(p))              # from straight on
    dx, dy = math.copysign(math.sin(turn), p), math.cos(turn)
    t = min(((BOARD - y) / dy if dy > 0 else -y / dy) if abs(dy) > 1e-9 else 9e9, ((BOARD - x) if dx > 0 else x) / abs(dx) if abs(dx) > 1e-9 else 9e9)
    return [(x, 0), (x, y), (x + t * dx, y + t * dy)]


def wedge_way(x, middle, width, tip):
    """A corner of 90 degrees that points at the player: the ball leaves to the left or to the right."""
    if abs(x - middle) >= (width + BALL) / 2:
        return [(x, 0), (x, BOARD)]
    y = tip - BALL / math.sqrt(2) + abs(x - middle)
    return [(x, 0), (x, y), (0 if x < middle else BOARD, y)]


def touched(ways):
    return sum(len(w) == 3 for w in ways)


def draw(c, ways, colour, back):
    for w in ways:
        hit = len(w) == 3
        c.path(w, color=back if hit else colour, width=1.2 if hit else 0.7, arrow="->")
