"""I3, Chapter 4, Section 4: rings that slip and walk. fig:hap-ring-slips, fig:hap-count-slip, fig:hap-walk, fig:hap-cold-warm."""

import math

from _i3 import EMPTY, GIFT, HYDROGEN, METAL, page, say
from _i3_complex import draw
from _i3_held import ball, corners, held, legs, skeleton, square

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("i3-04-ring-slips", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="Left a ring of five on a metal with three carbon monoxide, all five atoms hold. An arrow with two ends. Right the ring has slipped to one side: three atoms hold, "
            "two are free and lean away, and an open square marks an empty place at the metal.")
def slips(c):
    page(c, FULL, 2.4)
    for x, eta, title in ((2.9, 5, r"$\eta^5$"), (10.3, 3, r"$\eta^3$")):
        o = (x, 2.65)
        at = draw(c, o, held(eta, places=legs(start=90)), 75, 14, 0.86, letters=("M",))
        for j in range(5) if eta == 5 else (0, 1, 4):
            c.circle(at[1 + j], 0.11, fill=GIFT, color=GIFT, width=0.8)
        say(c, x - 2.3, 5.4, title, size="normalsize", pos="right")
        say(c, x - 1.45, 5.4, "all five atoms hold, 18" if eta == 5 else "three atoms hold, 16", pos="right")
        if eta == 3:
            c.segment((x + 0.52, 2.95), (x + 1.45, 3.35), color=EMPTY, width=1.2, dash="dashed")
            square(c, x + 1.72, 3.47)
            say(c, x + 2.08, 3.47, "empty", pos="right", color=EMPTY)
    c.arrow((6.5, 3.2), (7.4, 3.2), color="ink", width=1.4)
    c.arrow((6.6, 3.2), (5.6, 3.2), color="ink", width=1.4)


@figure("i3-04-count-while-it-slips", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Five steps from left to right at the heights 18, 16, 18, 16, 18. Ring eta five. Ring eta three, a place is empty. L has come. One carbon monoxide has left. "
            "The ring is eta five again.")
def steps(c):
    page(c, FULL, 2.3)
    y = lambda n: 2.6 + 0.85 * (n - 16)
    for n in (16, 18):
        c.segment((0.9, y(n)), (13.36, y(n)), color="light", width=0.8, dash="dashed")
        say(c, 0.75, y(n), f"${n}$", pos="left")
    rows = ((18, "7 + 5 + 6", r"$\eta^5$", "before"), (16, "7 + 3 + 6", r"$\eta^3$", "slipped"), (18, "7 + 3 + 6 + 2", r"$\eta^3$", "L has come"),
            (16, "7 + 3 + 4 + 2", r"$\eta^3$", "one CO has left"), (18, "7 + 5 + 4 + 2", r"$\eta^5$", "the ring is back"))
    last = None
    for k, (n, total, eta, words) in enumerate(rows):
        x = 2.05 + 2.5 * k
        assert sum(int(t) for t in total.split(" + ")) == n
        if last:
            c.segment((last[0] + 0.85, last[1]), (x - 0.85, y(n)), color="mutedtext", width=0.9, dash="dashed")
        c.segment((x - 0.85, y(n)), (x + 0.85, y(n)), color=GIFT if n == 18 else EMPTY, width=3.2)
        say(c, x, y(n) + 0.75, eta)
        say(c, x, y(n) + 0.33, f"${total}$", size="footnotesize")
        if n == 16:
            square(c, x, y(n) - 0.42, 0.17)
        say(c, x, 1.15, words)
        last = (x, y(n))
    square(c, 4.6, 0.45, 0.15)
    say(c, 4.9, 0.45, "an empty place at the metal", pos="right", color=EMPTY)


@figure("i3-04-ring-that-walks", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Four rings of five from above, with the hydrogen atoms numbered from 1 to 5. The iron sits at corner 1, then at corner 2, then at 3, then at 4. A bent arrow "
            "shows each step to the next corner.")
def walk(c):
    page(c, FULL, 2.2)
    for k in range(4):
        x, y, r = 1.75 + 3.33 * k, 2.95, 0.78
        pts = corners(5, x, y, r)
        far = corners(5, x, y, r + 0.55)
        for p, q in zip(pts, far, strict=True):
            c.segment(p, q, color="light", width=1.2)
        skeleton(c, pts, True)
        for j, q in enumerate(far):
            kind = min((j - k) % 5, (k - j) % 5)
            hue = (HYDROGEN, GIFT, METAL)[kind]
            c.circle(q, 0.22, fill=tint(hue, 0.55 if kind < 2 else 0.8), color=hue, width=1.0)
            say(c, *q, f"${j + 1}$", size="footnotesize")
        if k < 3:
            a = [90 - 72 * k - t for t in range(14, 59, 4)]
            c.path([(x + 1.5 * math.cos(math.radians(t)), y + 1.5 * math.sin(math.radians(t))) for t in a[:-1]], color="ink", width=1.1)
            p, q = ((x + 1.5 * math.cos(math.radians(t)), y + 1.5 * math.sin(math.radians(t))) for t in a[-2:])
            c.arrow(p, q, color="ink", width=1.1)
        u = math.radians(90 - 72 * k)
        ball(c, x + 0.32 * math.cos(u) * 0.6, y + 0.32 * math.sin(u) * 0.6, "Fe", 0.27)
        c.segment((x + 0.47 * math.cos(u), y + 0.47 * math.sin(u)), pts[k], color=METAL, width=2.4)
        say(c, x, 5.2, ("start", "after 1 step", "after 2 steps", "after 3 steps")[k])
    for x, hue, words in ((0.6, HYDROGEN, "at the corner with the iron"), (6.0, GIFT, "beside it"), (9.0, METAL, "far away")):
        c.circle((x, 0.75), 0.18, fill=tint(hue, 0.8 if hue == METAL else 0.55), color=hue, width=1.0)
        say(c, x + 0.35, 0.75, words, pos="right")


def trace(lines, w):
    """The height at a place, for lines of (place, hydrogen atoms)."""
    return lambda x: sum(n * w * w / ((x - p) ** 2 + w * w) for p, n in lines)


@figure("i3-04-cold-and-warm-lines", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Two spectra drawn from the idea. Warm: two sharp lines of the same height, five hydrogen atoms each. Cold: one line for five hydrogen atoms at the same place "
            "as before, and three smaller ones for 1, 2 and 2.")
def lines(c):
    page(c, FULL, 2.6)
    flat, one, near, far = 7.4, 10.9, 3.5, 5.0                          # chosen places on the page
    mean = (one + 2 * near + 2 * far) / 5
    warm, cold = ((flat, 5), (mean, 5)), ((flat, 5), (one, 1), (near, 2), (far, 2))
    for base, rows, words in ((3.75, warm, "warm"), (0.85, cold, "cold")):
        f = trace(rows, 0.045)
        xs = [1.9 + 0.0125 * k for k in range(881)]
        xs = sorted({*xs, *(p for p, _ in rows)})
        c.path([(x, base + 0.36 * f(x)) for x in xs], color=METAL, width=1.3)
        say(c, 0.2, base + 0.9, words, pos="right", size="normalsize")
        for p, n in rows:
            say(c, p, base + 0.36 * f(p) + 0.28, f"${n}$", color=GIFT if p == flat else HYDROGEN)
    say(c, 7.7, 4.75, "the flat ring", pos="right", color=GIFT)
    say(c, mean - 0.3, 4.75, "the walking ring", pos="left", color=HYDROGEN)
    c.segment((mean, 3.6), (mean, 0.95), color="light", width=1.0, dash="dashed")
    say(c, mean, 0.35, "the mean", size="footnotesize", color="mutedtext")
    say(c, 13.3, 6.3, "drawn from the idea, not measured", pos="left", color="mutedtext", size="footnotesize")
    say(c, 13.3, 0.35, "numbers: hydrogen atoms", pos="left", color="mutedtext", size="footnotesize")
