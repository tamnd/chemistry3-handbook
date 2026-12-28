"""I3, Chapter 8, Section 4: an alkene goes in too. fig:mig-clouds, fig:mig-plane, fig:mig-same-face, fig:mig-two-kinds, fig:mig-once,
fig:mig-check-product."""

import math

from _i3 import CARBON, EMPTY, GIFT, HYDROGEN, OXYGEN, SHORE, SOFT, bold, cross, hook, page, panel, say
from _i3_01 import table
from _i3_08 import beside, chip, metal

from chb.figlib import FULL, figure, tint


def egg(c, a, b, wide, hue, light=0.6, dash="solid", fill=True):
    """A cloud between the places a and b: an ellipse."""
    m, d = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), math.dist(a, b) / 2
    u = ((b[0] - a[0]) / (2 * d), (b[1] - a[1]) / (2 * d))
    pts = []
    for k in range(48):
        t = 2 * math.pi * k / 48
        x, y = d * math.cos(t), wide * math.sin(t)
        pts.append((m[0] + x * u[0] - y * u[1], m[1] + x * u[1] + y * u[0]))
    c.polygon(pts, color=hue, width=1.0, fill=tint(hue, light) if fill else None, dash=dash)


def ball(c, p, word, hue=CARBON, r=0.24):
    c.circle(p, r, fill=tint(hue, 0.75), color=hue, width=1.0)
    say(c, *p, rf"$\mathrm{{{word}}}$", size="footnotesize")


@figure("i3-08-clouds-of-the-step", size=(FULL, 1.95), aspect="auto", kind="orbital",
        alt="Three frames. A filled cloud lies between the metal and the methyl group, and an empty cloud stands on the carbon atom of the neighbour. "
            "The filled cloud leans over to the empty one. At the end the pair joins the two carbon atoms and the first place at the metal is empty.")
def clouds(c):
    page(c, FULL, 1.95)
    y = 1.85
    for k in range(3):
        x = 0.75 + 4.6 * k
        m, near, far = (x, y), (x + 1.6, y), (x + 2.75, y)
        if k < 2:
            for p, big in ((near, 1.0), (far, 0.62)):
                for sign in (1, -1):
                    egg(c, (p[0], p[1] + 0.12 * sign), (p[0], p[1] + sign * (0.12 + 1.05 * big)), 0.3 * big, EMPTY, 0.9, "dashed")
            top = (x, y + 1.85) if k == 0 else (x + 0.72, y + 1.72)
            egg(c, (m[0] + 0.05 * k, m[1] + 0.3), (top[0], top[1] - 0.1), 0.34, HYDROGEN, 0.55)
            c.segment(m, near, color=CARBON, width=1.6)
        else:
            top = (x + 1.75, y + 1.75)
            egg(c, (near[0], near[1] + 0.12), (top[0], top[1] - 0.1), 0.34, HYDROGEN, 0.55)
            c.segment(m, near, color=CARBON, width=1.6)
            c.rounded_rect(x - 0.45, y + 1.05, x + 0.45, y + 1.55, 0.2, color=EMPTY, width=1.2, dash="dashed")
            say(c, x, y + 1.3, "empty", color=EMPTY, size="footnotesize")
        for g in (0.055, -0.055) if k == 2 else (0.09, 0.0, -0.09):
            c.segment((near[0], y + g), (far[0], y + g), color=CARBON, width=1.2)
        metal(c, m)
        ball(c, near, "C")
        ball(c, far, "O", OXYGEN)
        ball(c, top, "CH_3", HYDROGEN, 0.32)
        say(c, x + 1.35, 0.3, ("a filled and an empty cloud", "the pair leans over", "one new bond, one empty place")[k], size="footnotesize", color="mutedtext")
        if k < 2:
            c.arrow((x + 3.25, y + 1.3), (x + 3.75, y + 1.3), width=1.4)


@figure("i3-08-four-in-one-plane", size=(FULL, 1.5), aspect="auto", kind="mechanism",
        alt="Three frames. A metal with a hydrogen atom, and beside it a double line of two carbon atoms. In the middle frame the four atoms make a square with broken "
            "lines. In the last frame the metal and the hydrogen atom sit on the two carbon atoms.")
def plane(c):
    page(c, FULL, 1.5)
    for k in range(3):
        x, y, w, h = 1.05 + 4.75 * k, 1.25, (2.0, 1.75, 1.7)[k], 1.9
        m, top, low, up = (x, y), (x, y + h), (x + w, y), (x + w, y + h)
        if k == 0:
            c.segment(m, top, color=CARBON, width=1.7)
            c.segment(low, up, color=CARBON, width=1.7)
            beside(c, low, up, CARBON, 1.7, (x, y), short=0.17)
            c.segment(m, (x + w - 0.1, y + h / 2), color=SHORE, width=1.2, dash="dashed")
        elif k == 1:
            c.polygon([m, top, up, low], color=None, fill=SOFT)
            for a, b in ((m, top), (top, up), (m, low)):
                c.segment(a, b, color=HYDROGEN, width=1.5, dash="dashed")
            c.segment(low, up, color=CARBON, width=1.7)
            c.segment((x + w - 0.1, y + 0.3), (x + w - 0.1, y + h - 0.3), color=HYDROGEN, width=1.3, dash="dashed")
        else:
            for a, b in ((m, low), (low, up), (up, top)):
                c.segment(a, b, color=CARBON, width=1.7)
        metal(c, m)
        ball(c, top, "H", HYDROGEN)
        ball(c, low, "C")
        ball(c, up, "C")
        say(c, x + w / 2, 0.35, ("side by side", "four in one plane", "one after the other")[k], color="mutedtext", size="footnotesize")
        if k == 2:
            c.rounded_rect(x - 1.05, y + 0.72, x - 0.13, y + 1.2, 0.2, color=EMPTY, width=1.2, dash="dashed")
            say(c, x - 0.59, y + 0.96, "empty", color=EMPTY, size="footnotesize")
        if k < 2:
            c.arrow((x + w + 0.65, y + h / 2), (x + w + 1.35, y + h / 2), width=1.5)


@figure("i3-08-same-face", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Two flat alkenes. On the left the metal and the hydrogen atom both come from above. On the right the metal comes from above and the hydrogen atom from below, "
            "and this drawing has a cross.")
def face(c):
    page(c, FULL, 2.2)
    for k in range(2):
        x, y = 3.4 + 6.8 * k, 2.55
        c.polygon([(x - 2.4, y - 0.62), (x + 1.7, y - 0.62), (x + 2.4, y + 0.62), (x - 1.7, y + 0.62)], color=SHORE, width=0.9, fill=SOFT)
        a, b = (x - 0.62, y), (x + 0.62, y)
        for p, sign in ((a, -1), (b, 1)):
            for dy in (0.42, -0.42):
                c.segment(p, (p[0] + 0.72 * sign, y + dy), color=CARBON, width=1.6)
        c.segment(a, b, color=CARBON, width=1.7)
        c.segment((a[0] + 0.1, y - 0.1), (b[0] - 0.1, y - 0.1), color=CARBON, width=1.7)
        metal(c, (a[0], y + 1.95))
        c.arrow((a[0], y + 1.52), (a[0], y + 0.2), color=GIFT, width=1.6)
        q = (b[0], y + 1.95) if k == 0 else (b[0], y - 1.75)
        chip(c, q, "H")
        c.arrow((q[0], q[1] - 0.32 if k == 0 else q[1] + 0.32), (q[0], y + 0.2 if k == 0 else y - 0.25), color=HYDROGEN, width=1.6)
        if k == 0:
            c.segment((a[0] + 0.36, y + 1.95), (b[0] - 0.26, y + 1.95), color=CARBON, width=1.7)
            hook(c, x - 2.2, 4.6)
            say(c, x, 0.4, "both from one side", color="mutedtext")
        else:
            cross(c, x - 2.2, 4.6)
            say(c, x - 1.55, 0.4, "not from two sides", color="mutedtext")


@figure("i3-08-carbonyl-or-alkene", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table that compares carbon monoxide and ethene as partners. With carbon monoxide the metal and the group end on one carbon atom, with ethene on two "
            "neighbours. The count falls by two in both.")
def kinds(c):
    page(c, FULL, 2.35)
    table(c, 0.1, 5.85, [3.9, 4.7, 4.7],
          [("", "carbon monoxide", "ethene"), ("before", r"$\mathrm{CH_3{-}M{-}CO}$", r"$\mathrm{H{-}M\cdots C_2H_4}$"),
           ("after", r"$\mathrm{M{-}CO{-}CH_3}$", r"$\mathrm{M{-}CH_2{-}CH_2{-}H}$"),
           ("the two ends sit on", bold("one") + " carbon atom", bold("two") + " neighbours"),
           ("four atoms in a plane?", "not asked for", "yes"), ("count and empty place", r"$-2$, one place", r"$-2$, one place"),
           ("the way back", "the group walks back", "beta elimination")], 0.79)


@figure("i3-08-why-co-goes-in-once", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="A sketch of energies without a scale. After one carbon monoxide the way to a second one goes uphill, the way to ethene goes downhill.")
def once(c):
    page(c, FULL, 2.5)
    c.arrow((0.7, 0.5), (0.7, 6.0), width=1.0)
    say(c, 0.95, 5.95, "energy, a sketch without a scale", pos="right", size="footnotesize")
    lines = ((1.2, 4.0, 3.6, r"$\mathrm{M{-}CO{-}R}$", "ink"), (5.6, 8.4, 4.75, r"$\mathrm{M{-}CO{-}CO{-}R}$", "#BE123C"),
             (5.6, 8.4, 2.1, r"$\mathrm{M{-}CH_2CH_2{-}CO{-}R}$", GIFT), (10.1, 12.9, 0.95, r"$\mathrm{M{-}CO{-}CH_2CH_2{-}CO{-}R}$", GIFT))
    for a, b, y, words, hue in lines:
        c.segment((a, y), (b, y), color=hue, width=2.4)
        say(c, (a + b) / 2, y + (0.33 if y > 1 else -0.38), words)
    for p, q, hue in (((4.0, 3.6), (5.6, 4.75), "#BE123C"), ((4.0, 3.6), (5.6, 2.1), GIFT), ((8.4, 2.1), (10.1, 0.95), GIFT)):
        c.segment(p, q, color=hue, width=1.2, dash="dashed")
    say(c, 4.6, 4.75, "+ CO", color="#BE123C")
    say(c, 4.35, 2.35, "+ ethene", pos="center", color=GIFT)
    say(c, 9.6, 1.95, "+ CO", color=GIFT)
    cross(c, 8.85, 4.75)


@figure("i3-08-check-draw-the-product", size=(FULL, 1.75), aspect="auto", kind="mechanism",
        alt="A ring of five carbon atoms with one double line and a metal with heavy hydrogen. Two products: in A the metal and the heavy hydrogen stand on one side of the "
            "ring, in B on two sides.")
def product(c):
    page(c, FULL, 1.75)

    def ring(x, y, double=False):
        pts = [(x + 0.78 * math.cos(math.radians(a)), y + 0.78 * math.sin(math.radians(a))) for a in (54, 126, 198, 270, 342)]
        c.polygon(pts, color="ink", width=1.7)
        if double:
            beside(c, pts[1], pts[0], "ink", 1.7, (x, y))
        return pts

    def wedge(p, q, solid):
        d = math.dist(p, q)
        v = (-(q[1] - p[1]) / d * 0.09, (q[0] - p[0]) / d * 0.09)
        if solid:
            c.polygon([p, (q[0] + v[0], q[1] + v[1]), (q[0] - v[0], q[1] - v[1])], color=None, fill="ink")
        else:
            for k in range(1, 7):
                t = k / 6.5
                m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
                c.segment((m[0] + t * v[0], m[1] + t * v[1]), (m[0] - t * v[0], m[1] - t * v[1]), color="ink", width=1.2)

    ring(1.3, 1.7, True)
    say(c, 2.6, 1.7, "+", size="large")
    c.segment((3.3, 1.7), (4.3, 1.7), color=CARBON, width=1.7)
    metal(c, (3.3, 1.7))
    say(c, 4.45, 1.7, r"$\mathrm{^{2}H}$", color=HYDROGEN)
    c.arrow((5.0, 1.7), (6.2, 1.7), width=1.7)
    for x, letter, solid in ((8.0, "A", True), (11.6, "B", False)):
        panel(c, x - 1.6, 0.15, x + 1.6, 4.3)
        say(c, x - 1.25, 3.92, bold(letter), size="large")
        pts = ring(x, 1.45)
        m, h = (pts[1][0] - 0.42, pts[1][1] + 0.85), (pts[0][0] + 0.42, pts[0][1] + 0.85)
        wedge(pts[1], (m[0] + 0.13, m[1] - 0.28), True)
        wedge(pts[0], (h[0] - 0.08, h[1] - 0.22), solid)
        metal(c, m, r=0.3)
        say(c, *h, r"$\mathrm{^{2}H}$", color=HYDROGEN)
