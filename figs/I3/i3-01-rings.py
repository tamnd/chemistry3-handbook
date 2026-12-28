"""I3, Chapter 1, Section 3, the lab with discs and its problem: two rings that turn. fig:snd-in-space, fig:snd-ring-above-ring, fig:snd-turning,
fig:snd-blurred, fig:snd-cold-warm, fig:snd-discs, fig:snd-problem-groups, fig:snd-answer-forms."""

import math
import random

from _i3 import EDGE, GIFT, METAL, SOFT, bold, page, panel, say
from _i3_01 import FAR, HIGH, SIDE, WIDE, five, ring_above, sandwich
from _i3_complex import draw
from chb.figlib import FULL, figure, tint

UPPER, LOWER = "#C2410C", "#475569"
HILL, ERROR, HEAT = 3.8, 1.3, 2.48                                      # kJ/mol: the hill of the gas with its error, and RT at 298 K
MARKS = {"A": ((0,), (0,)), "B": ((), (0, 1)), "C": ((0,), (2,)), "D": ((0, 2), ()), "E": ((3, 4), ()), "F": ((1,), (4,))}   # lower ring, upper ring


@figure("i3-01-ferrocene-in-space", size=(FULL, 2.7), aspect="auto", kind="molecule-3d",
        alt="Ferrocene from the side, corner over corner. Iron to carbon 206.4 picometres, carbon to carbon 144.0, iron to the middle of a ring 166. Beside it the "
            "triangle of these numbers.")
def in_space(c):
    page(c, FULL, 2.7)
    draw(c, (3.7, 3.5), sandwich(), 14, 14, 1.12)
    say(c, 3.7, 0.4, "10 hydrogen atoms in the planes of the rings", color="mutedtext", size="small")
    o, k = (8.7, 1.0), 2.05
    top, corner = (o[0], o[1] + k * HIGH), (o[0] + k * WIDE, o[1] + k * HIGH)
    c.polygon([o, top, corner], fill=SOFT, color=EDGE, width=1.4)
    c.path([(top[0], top[1] - 0.25), (top[0] + 0.25, top[1] - 0.25), (top[0] + 0.25, top[1])], color=EDGE, width=0.9)
    c.circle(o, 0.3, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label(o, r"\mathrm{Fe}", pos="center", gap=0, size="scriptsize")
    c.circle(corner, 0.17, fill=tint(METAL, 0.5), color=EDGE, width=1.0)
    c.circle(top, 0.05, fill=EDGE, color=EDGE, width=1.0)
    say(c, o[0] - 0.15, o[1] + 0.5 * k * HIGH, f"{100 * HIGH:.0f} pm", pos="left")
    say(c, o[0] + 0.5 * k * WIDE, top[1] + 0.3, f"{100 * WIDE:.1f} pm")
    say(c, o[0] + 0.5 * k * WIDE + 0.25, o[1] + 0.42 * k * HIGH, f"{100 * FAR:.1f} pm", pos="right")
    say(c, top[0], top[1] + 0.85, "middle of the ring", size="small", color="mutedtext")
    say(c, corner[0] + 0.3, corner[1], "carbon", size="small", color="mutedtext", pos="right")
    say(c, 10.2, 0.4, f"in the ring, carbon to carbon: {100 * SIDE:.1f} pm", size="small", color="mutedtext")


@figure("i3-01-ring-above-ring", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Three pairs of rings from above. Corner over corner, angle 0. Turned by 9 degrees. Corner over gap, turned by 36 degrees.")
def above(c):
    page(c, FULL, 2.0)
    for i, (turn, words) in enumerate(((0, "corner over corner"), (9, "a little turned"), (36, "corner over gap"))):
        o = (2.3 + 4.43 * i, 2.85)
        far = 1.45
        low, up = five(o, far), five(o, far * (0.88 if turn == 0 else 1), turn)
        if turn:
            c.polygon([o, low[0], up[0]], fill=tint(UPPER, 0.85), color=None, width=0)
        ring_above(c, o, far, 0, filled=False, hue=LOWER, width=1.2, dot=0.12)
        c.path(up, color=UPPER, width=2.0, closed=True)
        for p in up:
            c.circle(p, 0.11, fill=UPPER, color=UPPER, width=1.0)
        c.circle(o, 0.07, fill="ink", color="ink", width=1.0)
        say(c, o[0], 0.85, bold(f"{turn}°"))
        say(c, o[0], 0.4, words, size="small", color="mutedtext")
    ring = 4.72
    c.circle((3.55, ring), 0.1, fill=UPPER, color=UPPER, width=1.0)
    say(c, 3.75, ring, "upper ring", pos="right", size="small")
    c.circle((7.6, ring), 0.11, fill="white", color=LOWER, width=1.2)
    say(c, 7.8, ring, "lower ring", pos="right", size="small")


@figure("i3-01-turning-costs-little", size=(FULL, 2.35), aspect="auto", kind="energy-profile",
        alt="A curve with five equal hills from 0 to 360 degrees. The hills are 3.8 kilojoules per mole high with an error of 1.3. A dashed line at 2.48 marks RT at "
            "298 kelvin.")
def turning(c):
    page(c, FULL, 2.35)
    x = lambda a: 1.5 + a / 360 * 9.6
    y = lambda e: 1.15 + 0.78 * e
    f = lambda a, h: h / 2 * (1 - math.cos(math.radians(5 * a)))
    grid = range(0, 361, 3)
    c.polygon([(x(a), y(f(a, HILL + ERROR))) for a in grid] + [(x(a), y(f(a, HILL - ERROR))) for a in reversed(grid)], fill=tint(UPPER, 0.8), color=None, width=0)
    c.path([(x(a), y(f(a, HILL))) for a in grid], color=UPPER, width=2.0)
    c.segment((x(0), y(HEAT)), (x(360), y(HEAT)), color=GIFT, width=1.3, dash="dashed")
    c.label((x(360) + 0.15, y(HEAT)), r"RT = 2.5", pos="right", gap=0, color=GIFT, math=True)
    say(c, x(360) + 0.15, y(HILL), r"hill 3.8 $\pm$ 1.3", pos="right", color=UPPER)
    c.arrow((x(0), y(0)), (x(0), 5.75), color="ink", width=0.9)
    c.arrow((x(0), y(0)), (x(360) + 0.5, y(0)), color="ink", width=0.9)
    for e in range(6):
        c.segment((x(0) - 0.1, y(e)), (x(0), y(e)), color="ink", width=0.9)
        say(c, x(0) - 0.2, y(e), str(e), pos="left", size="small")
    for a in range(0, 361, 72):
        c.segment((x(a), y(0)), (x(a), y(0) - 0.1), color="ink", width=0.9)
        say(c, x(a), y(0) - 0.35, f"{a}°", size="small")
    say(c, x(180), 0.3, "angle between the rings", size="small", color="mutedtext")
    say(c, 1.75, 5.65, "energy, kJ/mol", pos="right", size="small", color="mutedtext")


@figure("i3-01-a-blurred-ring", size=(FULL, 2.0), aspect="auto", kind="crystal",
        alt="Simulated. Left one ring of five spots. Middle forty rings in two ways laid on each other, ten spots of half strength. Right forty rings at any angle, a "
            "smooth band.")
def blurred(c):
    page(c, FULL, 2.0)
    rng = random.Random(1951)
    for i, words in enumerate(("one ring", "40 rings, two ways", "40 rings, any way")):
        o = (2.3 + 4.43 * i, 2.85)
        c.circle(o, 2.05, fill="#0F172A", color=None, width=0)
        for _ in range(1 if i == 0 else 40):
            start = 0.0 if i == 0 else rng.choice((0.0, 33.7)) if i == 1 else rng.uniform(0, 72)
            for p in five(o, 1.35, start):
                q = (p[0] + rng.gauss(0, 0.07 if i else 0), p[1] + rng.gauss(0, 0.07 if i else 0))
                if i == 0:
                    for r, light in ((0.26, 0.25), (0.18, 0.5), (0.1, 1.0)):
                        c.circle(q, r, fill="#FDE68A", color=None, width=0, opacity=light)
                else:
                    c.circle(q, 0.13, fill="#FDE68A", color=None, width=0, opacity=0.09)
        say(c, o[0], 0.35, words)


@figure("i3-01-cold-and-warm-crystal", size=(FULL, 2.25), aspect="auto", kind="crystal",
        alt="Three fields. Warm crystal: each ring in two places, the mean looks staggered. Below 164 kelvin: one place each, 9 degrees from corner over corner. The "
            "third form: 0 degrees.")
def cold(c):
    page(c, FULL, 2.25)
    rows = (("warm", "two places for each ring", "only the mean: 36°"), ("below 164 K", "one place for each ring", "about 9°"),
            ("third form, cold", "one place for each ring", "0°"))
    for i, (title, first, second) in enumerate(rows):
        x = 2.27 + 4.46 * i
        panel(c, x - 2.17, 0.1, x + 2.17, 5.6, title)
        o, far = (x, 3.2), 1.35
        if i == 0:
            for start, line in ((-16.85, "solid"), (16.85, "dashed")):
                c.path(five(o, far, start), color=LOWER, width=1.0, closed=True, dash=line)
                c.path(five(o, 0.84 * far, start + 36), color=UPPER, width=1.3, closed=True, dash=line)
        else:
            ring_above(c, o, far, 0, filled=False, hue=LOWER, width=1.2, dot=0.11)
            up = five(o, far * (1 if i == 1 else 0.88), 9 if i == 1 else 0)
            c.path(up, color=UPPER, width=1.9, closed=True)
            for p in up:
                c.circle(p, 0.1, fill=UPPER, color=UPPER, width=1.0)
        c.circle(o, 0.07, fill="ink", color="ink", width=1.0)
        say(c, x, 1.15, first, size="small", color="mutedtext")
        say(c, x, 0.55, second)


def discs(c, o, low, up, big=1.3, small=0.8, turn=0.0, mirror=1, paper=False):
    """Two rings from above, the small one on the large one, with groups at the marks low and up. mirror is -1 for the picture in a mirror."""
    put = lambda pts: [(o[0] + mirror * (x - o[0]), y) for x, y in pts]
    for r, marks, start, hue, fill in ((big, low, 0.0, LOWER, "white"), (small, up, turn, UPPER, tint(UPPER, 0.9))):
        pts = put(five(o, r, start))
        if paper:
            c.circle(o, r + 0.28, fill=fill, color=hue, width=1.2)
        else:
            c.path(pts, color=hue, width=1.5, closed=True, fill=fill)
        for k, p in enumerate(pts):
            if k in marks:
                c.circle(p, 0.15, fill=hue, color=hue, width=1.0)
            else:
                c.circle(p, 0.055, fill="white", color=hue, width=1.0)
    c.circle(o, 0.05, fill="ink", color="ink", width=1.0)


@figure("i3-01-paper-discs", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left, a small paper disc with five marks on a large one with five marks. Right, a pair with one group on each disc, a line for the mirror, and its picture.")
def paper(c):
    page(c, FULL, 2.3)
    discs(c, (2.7, 3.15), (), (), big=2.05, small=1.25, turn=20, paper=True)
    say(c, 2.7, 0.4, "one disc on the other", color="mutedtext", size="small")
    for x, side in ((7.6, 1), (11.4, -1)):
        discs(c, (x, 3.15), (0,), (1,), big=1.35, small=0.8, mirror=side, paper=True)
    c.segment((9.5, 1.2), (9.5, 5.1), color=METAL, width=2.4)
    say(c, 9.5, 5.4, "mirror", color="mutedtext", size="small")
    say(c, 7.6, 0.95, "a pair")
    say(c, 11.4, 0.95, "its picture")
    say(c, 9.5, 0.4, "Turn the upper disc: can one become the other?", color="mutedtext", size="small")


@figure("i3-01-problem-two-groups", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Six drawings of two rings from above. A, one group on each ring, over each other. B, two on the small ring side by side. C, one on each, apart. D, two on "
            "the large ring with a corner between. E, two on the large ring side by side. F, one on each, apart.")
def groups(c):
    page(c, FULL, 3.0)
    for i, (name, (low, up)) in enumerate(MARKS.items()):
        o = (2.25 + 4.45 * (i % 3), 5.55 - 3.75 * (i // 3))
        discs(c, o, low, up, big=1.45, small=0.85)
        say(c, o[0] - 1.75, o[1] + 1.25, bold(name))


@figure("i3-01-answer-three-forms", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="Three groups. A, C and F with one group on each ring. B and E with two groups side by side on one ring. D with two groups on one ring and a corner "
            "between.")
def answer(c):
    page(c, FULL, 2.05)
    for x0, x1, names, words, share in ((0.1, 6.55, "ACF", "one on each ring", "25/45"), (6.7, 11.0, "BE", "two side by side", "10/45"),
                                        (11.15, 13.36, "D", "one between", "10/45")):
        panel(c, x0, 0.1, x1, 5.1, "")
        n = len(names)
        for k, name in enumerate(names):
            x = x0 + (k + 0.5) * (x1 - x0) / n
            low, up = ((0,), (0,)) if n == 3 else ((0, 1), ()) if n == 2 else ((4, 1), ())
            discs(c, (x, 3.0), low, up, big=0.86, small=0.5)
            say(c, x, 4.6, bold(name))
        say(c, (x0 + x1) / 2, 1.3, words, size="small")
        say(c, (x0 + x1) / 2, 0.65, share)


def check():
    kind = {}
    for name, (low, up) in MARKS.items():
        gap = lambda m: min((m[0] - m[1]) % 5, (m[1] - m[0]) % 5) if len(m) == 2 else 0
        kind[name] = (1, 1) if len(low) == 1 else (2, gap(low or up))
    assert kind == {"A": (1, 1), "B": (2, 1), "C": (1, 1), "D": (2, 2), "E": (2, 1), "F": (1, 1)}
    print("the six drawings of I3, Chapter 1: checked")


if __name__ == "__main__":
    check()
