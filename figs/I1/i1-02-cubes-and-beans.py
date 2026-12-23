"""I1, Chapter 2, Section 7: the dish with salt cubes and the flat crystal of beans."""

import math

from _i1_02 import MARK, PULL, PUSH, page

from chb.figlib import FULL, figure

DARK, PALE = "#4A3A30", "#EBDCB2"


@figure("i1-02-lab-salt-cubes", size=(FULL, 2.5), panels=2, kind="apparatus",
        alt="Left, a flat dish with a little salt water and a few crystals on its bottom, under a sheet of paper that is folded "
            "like a roof, with gaps for the air. The dish has the words: salt water, do not drink. Right, one crystal, a "
            "rectangle seen from above, with three paper corners of 60, 90 and 120 degrees. Only the corner of 90 fits.")
def lab_salt_cubes(left, right):
    c = left
    c.view(-3.2, 3.2, -2.4, 2.9)
    c.polygon([(-2.35, -0.9), (2.35, -0.9), (2.12, -1.55), (-2.12, -1.55)], fill="#D6E8F5", color="none", width=0)
    c.path([(-2.62, -0.1), (-2.12, -1.55), (2.12, -1.55), (2.62, -0.1)], color="ink", width=2.2)
    for x, w in ((-1.5, 0.3), (-0.75, 0.42), (0.1, 0.26), (0.8, 0.5), (1.55, 0.24)):
        c.polygon([(x, -1.52), (x + w, -1.52), (x + w, -1.52 + 0.75 * w), (x, -1.52 + 0.75 * w)], fill="white", color="ink", width=0.7)
    c.path([(-2.95, 0.42), (0, 1.55), (2.95, 0.42)], color="ink", width=1.8)
    c.text((0, 1.55), "roof of paper", pos="above", gap=5, size="footnotesize")
    for s in (-1, 1):
        c.path([(s * 1.2, -0.7), (s * 1.75, 0.0), (s * 2.95, 0.12)], color=PULL, width=1.4, arrow="->")
    c.text((0, 0.12), "water vapour", size="footnotesize", color=PULL)
    c.text((0, -1.95), "salt water, do not drink", size="footnotesize", color=PUSH)
    c.caption = "the dish from the side"
    c = right
    c.view(-3.2, 3.2, -2.4, 2.9)
    for i, (angle, fits) in enumerate(((60, False), (90, True), (120, False))):
        x, y = (-2.6, -0.55, 1.8)[i], -0.35
        w, h = 1.05, 0.8
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="#E9EEF2", color="ink", width=0.9)
        c.polygon([(x + 0.16, y + 0.12), (x + w - 0.16, y + 0.12), (x + w - 0.16, y + h - 0.12), (x + 0.16, y + h - 0.12)], fill="white", color="muted", width=0.5)
        t = math.radians(angle)                                          # the corner lies around the lower left corner of the crystal
        long, broad = 1.2, 0.25
        u, v = (1, 0), (math.cos(t), math.sin(t))
        half = broad / math.sin(t / 2)
        n = (-math.cos(t / 2) * half, -math.sin(t / 2) * half)
        pts = [(x + long * v[0], y + long * v[1]), (x, y), (x + long * u[0], y),
               (x + long * u[0], y + n[1]), (x + n[0], y + n[1]), (x + n[0] + (long * v[1] - n[1]) * v[0] / v[1], y + long * v[1])]
        c.polygon(pts, fill="#F8D9A8" if fits else "#F3EAD9", color=MARK if fits else "muted", width=2.0 if fits else 0.9)
        c.label((x + 0.55, y - 0.35), rf"{angle}^\circ", pos="below", gap=5)
        c.text((x + 0.55, y - 1.35), "fits" if fits else "no", size="footnotesize", color=MARK if fits else "mutedtext")
    c.caption = "three corners at one crystal, from above"


@figure("i1-02-lab-bean-crystal", size=(FULL, 2.9), kind="drawing",
        alt="A square of seven by seven beans on squared paper, dark and pale in turn, with a dark one in the middle. Three "
            "square frames cut through the beans of the first, the second and the third ring. Beside it: a bean on a side of "
            "the frame is cut in half, one at a corner is cut to one quarter.")
def lab_bean_crystal(c):
    page(c, FULL, 2.9)
    x0, y0, d = 3.7, 3.68, 0.98
    for i in range(-3, 4):
        for a, b in (((x0 + d * i, y0 - 3.55 * d), (x0 + d * i, y0 + 3.55 * d)), ((x0 - 3.55 * d, y0 + d * i), (x0 + 3.55 * d, y0 + d * i))):
            c.segment(a, b, color="light", width=0.7)
    count = {DARK: 0, PALE: 0}
    for i in range(-3, 4):
        for j in range(-3, 4):
            colour = PALE if (i + j) % 2 else DARK
            count[colour] += 1
            t = [2 * math.pi * k / 48 for k in range(49)]
            c.polygon([(x0 + d * i + 0.34 * math.cos(s), y0 + d * j + 0.23 * math.sin(s)) for s in t], fill=colour, color="ink", width=0.7)
    assert count == {DARK: 25, PALE: 24}
    for n, colour, dash in ((1, PULL, "solid"), (2, PUSH, "dashed"), (3, MARK, "solid")):
        c.polygon([(x0 - n * d, y0 - n * d), (x0 + n * d, y0 - n * d), (x0 + n * d, y0 + n * d), (x0 - n * d, y0 + n * d)], fill="none", color=colour, width=2.2, dash=dash)
        c.text((x0 + 3.55 * d + 0.15, y0 + (n - 1.5) * 0.7 + 1.9), ("first frame", "second frame", "third frame")[n - 1], pos="right", gap=4, color=colour, size="footnotesize")
    for y, part, words in ((2.7, 0.5, "on a side: one half"), (1.0, 0.25, "at a corner: one quarter")):
        x = 8.55
        t = [2 * math.pi * k / 96 for k in range(97)]
        whole = [(x + 0.68 * math.cos(s), y + 0.46 * math.sin(s)) for s in t]
        c.path(whole, color="muted", width=0.8, dash="dashed")
        c.polygon([(min(u, x), v if part == 0.5 else max(v, y)) for u, v in whole], fill=PALE, color="ink", width=0.8)
        c.segment((x, y - 0.75 if part == 0.5 else y), (x, y + 0.75), color=MARK, width=2.2)
        if part == 0.25:
            c.segment((x - 0.95, y), (x, y), color=MARK, width=2.2)
        c.text((x + 0.8, y), words, pos="right", gap=4, size="footnotesize")
