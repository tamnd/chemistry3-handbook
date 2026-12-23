"""Q1, Chapter 12, fig:huc-left-out. Three things that the table does not know: the push, the frame, and unequal neighbours."""

from _q1_12 import BACK, CARBON, FULL, GAIN, KINETIC, MARK, SQUARE, atoms, bar, electron, flat, lines, math, np, page, sticks, tint

from chb.figlib import figure


def overlap(r):
    """The overlap of two 2p functions side by side at r in picometres, with the Slater exponent 1.625 of carbon."""
    t = 1.625 * r / 52.9177
    return math.exp(-t) * (1 + t + 2 * t * t / 5 + t**3 / 15)


@figure("q1-12-what-is-left-out", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures. Left, two electrons at one atom with two red arrows that point away from each other. Middle, a ring of eight atoms, once flat and once bent like a tub, with an arrow "
            "between them. Right, two bonds, a short one with a tall bar and a long one with a lower bar.")
def left_out(c):
    page(c, FULL, 2.6)
    for x in (4.45, 9.0):
        c.segment((x, 0.5), (x, 6.2), color="light", width=0.7, layer=BACK)
    # the push
    c.circle((2.2, 3.9), 1.05, color=SQUARE, width=0.9, fill=tint(SQUARE, 0.8), layer=BACK)
    c.circle((2.2, 3.9), 0.12, color=None, fill=CARBON, layer=MARK)
    electron(c, 1.75, 3.9, True, 0.7)
    electron(c, 2.65, 3.9, False, 0.7)
    c.arrow((1.5, 3.9), (0.55, 3.9), color=KINETIC, width=1.6)
    c.arrow((2.9, 3.9), (3.85, 3.9), color=KINETIC, width=1.6)
    lines(c, 2.2, 1.35, "Two electrons push", "each other.", step=0.5)
    # the frame
    eight = [(math.cos(math.radians(45 * k - 22.5)), math.sin(math.radians(45 * k - 22.5))) for k in range(8)]
    bonds = [(k, (k + 1) % 8) for k in range(8)]
    for y, up in ((5.15, 0.0), (2.95, 0.3)):
        p = [np.array(flat(q, (6.72, y), 1.35, 0.4)) + np.array([0, up * (1 if (k // 2) % 2 == 0 else -1)]) for k, q in enumerate(eight)]
        sticks(c, p, bonds, width=1.7)
        atoms(c, p, 0.1)
    c.arrow((6.72, 4.5), (6.72, 3.75), color="muted")
    lines(c, 6.72, 1.35, "The frame bends.")
    # the neighbours
    for x, r, words in ((10.15, 133.9, "134 pm"), (12.2, 147.6, "148 pm")):
        s = overlap(r)
        assert round(s, 3) in (0.270, 0.215)
        half = 0.55 * r / 140
        sticks(c, [(x - half, 5.3), (x + half, 5.3)], [(0, 1)], width=2.0)
        atoms(c, [(x - half, 5.3), (x + half, 5.3)], 0.13)
        c.text((x, 5.75), words, size="footnotesize")
        bar(c, x - 0.3, 2.1, x + 0.3, 2.1 + 9.5 * s, GAIN, k=0.6)
    c.segment((9.4, 2.1), (12.95, 2.1), color="ink", width=0.9)
    lines(c, 11.2, 1.35, "A long bond", "couples less.", step=0.5)
