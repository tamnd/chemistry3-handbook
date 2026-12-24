"""O2, Chapter 14, fig:ser-strain. Two roads down from an amide; the heights show the idea and are not measured."""

from _o2_14 import CENTRE, OUT, general, lines, mark, np, page, words

from chb.figlib import FULL, figure

H = 2.85
R3 = 0.866


def road(start, top, end, x0, x1, peak=0.42):
    """A smooth road from the height start over the height top down to the height end."""
    x = np.linspace(0, 1, 160)
    up = start + (top - start) * np.sin(np.clip(x / peak, 0, 1) * np.pi / 2) ** 2
    down = end + (top - end) * np.cos(np.clip((x - peak) / (0.92 - peak), 0, 1) * np.pi / 2) ** 2
    return np.stack([x0 + (x1 - x0) * x, np.where(x < peak, up, down)], axis=1)


@figure("o2-14-strain-opens-it", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Energy against the way of the reaction, without numbers. A brown road starts low at an open amide, goes over a high hill and ends lower. A teal road starts much higher at a "
            "beta-lactam, goes over a low hill and ends at the same height as the first. Double arrows show the two hills.")
def two_roads(c):
    page(c, FULL, H)
    x0, x1 = 3.6, 11.9
    c.path([(0.75, 0.75), (0.75, 6.9)], color="ink", width=1.0, arrow="->")
    c.path([(0.75, 0.75), (13.2, 0.75)], color="ink", width=1.0, arrow="->")
    words(c, 0.95, 6.75, "energy", pos="right")
    words(c, 7.6, 0.38, "way of the reaction")
    low, high, top1, top2, end = 2.15, 4.3, 5.75, 5.2, 1.3
    c.path(road(low, top1, end, x0, x1), color=OUT, width=1.8)
    c.path(road(high, top2, end, x0, x1, 0.27), color=CENTRE, width=1.8)
    peak, first = (x0 + s * (x1 - x0) for s in (0.42, 0.27))
    c.path([(x0, low), (peak + 0.2, low)], color=OUT, width=0.7, dash="dashed")
    c.path([(x0, high), (first + 0.2, high)], color=CENTRE, width=0.7, dash="dashed")
    for x, a, b, ink in ((peak, low, top1, OUT), (first, high, top2, CENTRE)):
        c.path([(x, a), (x, b)], color=ink, width=1.1, arrow="<->")
    words(c, peak + 0.18, 3.1, "high hill", OUT, "right")
    words(c, first - 0.2, 5.6, "low hill", CENTRE)
    _, at = general(c, "[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5), 5: (2 * R3, 0)}, 1.95, 1.85, names={1: "R", 5: "R'"},
                    colours={4: OUT}, bond=0.62, anchor=2)
    mark(c, at(2), CENTRE, k=0.6, r=0.22)
    _, at = general(c, "[C:2]1(=[O:3])[NH:4][CH2:5][CH2:6]1", {2: (0, 0), 3: (-0.707, 0.707), 4: (1, 0), 5: (1, -1), 6: (0, -1)}, 1.95, 4.9, colours={4: OUT}, bond=0.72, anchor=2)
    mark(c, at(2), CENTRE, k=0.6, r=0.22)
    words(c, 12.6, 1.3, "opened")
    lines(c, 10.6, 5.7, ["heights: an idea,", "not measured"], "muted")
