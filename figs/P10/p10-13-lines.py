"""P10, Chapter 13: from the decay to two photons, lines in a ring of detectors, the time on a line, and what makes a picture soft."""

from _p10_pet import (BACK, BAD, BETA, FILL, FULL, GAMMA, GREY, INK, LABEL, MARK, MOTHER, PALE, SHINE, Plot, W, bold, card, ellipse, figure, lines, math, np, page,
                      rect, ring, says, seat, spot, tint, way, wave, words)

N = 40


def crooked(c, p, n, step, seed, color=BETA, width=1.4, turn=0.75, first=0.3):
    """A crooked way of n steps that get shorter. Gives back its end."""
    rng = np.random.default_rng(seed)
    a, pts = first, [p]
    for k in range(n):
        a += rng.normal(0, turn * (0.35 + 0.65 * k / n))
        s = step * (1.25 - 0.8 * k / n)
        pts.append((pts[-1][0] + s * math.cos(a), pts[-1][1] + s * math.sin(a)))
    c.path(pts, color=color, width=width)
    return pts[-1]


@figure("p10-13-out-and-meet", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left a nucleus of fluorine-18. A blue crooked way of the positron leads away from it. At its end the positron meets an electron, and two green photons fly off in opposite directions.")
def out_and_meet(c):
    """P10, Chapter 13, fig:pet-out-and-meet."""
    page(c, FULL, 2.6)
    x, y = 2.3, 3.2
    for k in range(18):
        a, r = 2.4 * k, 0.115 * math.sqrt(k + 0.4)
        c.circle((x + r * math.cos(a), y + r * math.sin(a)), 0.13, color=INK, fill=tint(BAD, 0.4) if k % 2 == 0 else tint(GREY, 0.5), width=0.6, layer=MARK)
    words(c, x, y - 1.05, r"$^{18}$F")
    words(c, x, y - 1.6, "one decays", color=GREY)
    end = crooked(c, (x + 0.6, y + 0.15), 26, 0.27, 7)
    words(c, 4.6, 5.0, r"the positron, $\beta^{+}$", color=BETA)
    assert 6.0 < end[0] < 9.6 and 2.0 < end[1] < 4.8, end
    u = np.array([math.cos(1.05), math.sin(1.05)])
    e = np.array(end)
    wave(c, tuple(e + 0.2 * u), tuple(e + 2.9 * u))
    wave(c, tuple(e - 0.2 * u), tuple(e - 2.9 * u))
    c.circle(end, 0.17, color=INK, fill=SHINE, width=1.0, layer=MARK)
    lines(c, e[0] + 1.9, e[1] + 0.25, ("here it meets", "an electron,", "and both are gone"))
    c.segment((e[0] + 1.75, e[1]), (e[0] + 0.3, e[1]), color=GREY, width=0.8)
    words(c, e[0] + 2.0, 5.9, "511 keV", color=GAMMA, pos="right")
    words(c, e[0] - 1.8, 0.75, "511 keV", color=GAMMA, pos="left")
    words(c, 13.2, 0.25, "drawn, not to scale", pos="left", color="mutedtext")


def pair(rng, at, blur=0.04):
    """The two detectors that a pair from the place `at` (in units of the inner radius) hits."""
    a = rng.uniform(0, math.pi)
    p = np.asarray(at) + rng.normal(0, blur, 2)
    u = np.array([math.cos(a), math.sin(a)])
    b = float(p @ u)
    root = math.sqrt(b * b - float(p @ p) + 1)
    out = []
    for s in (-b + root, -b - root):
        q = p + s * u
        out.append(int((math.atan2(q[1], q[0]) % (2 * math.pi)) / (2 * math.pi) * N))
    return out


@figure("p10-13-many-lines-one-spot", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three rings of forty detectors. After 4 pairs four lines cross roughly at one place. After 16 pairs the place is easy to see. After 64 pairs the lines make a bright knot at the spot.")
def many_lines(c):
    """P10, Chapter 13, fig:pet-many-lines."""
    page(c, FULL, 2.35)
    rng = np.random.default_rng(5)
    every = [pair(rng, (0.3, 0.25)) for _ in range(64)]
    r = 1.8
    for j, n in enumerate((4, 16, 64)):
        x, y = 2.25 + 4.48 * j, 3.45
        lit = {k for p in every[:n] for k in p}
        ring(c, x, y, r, N, 0.25, lit=lit)
        for a, b in every[:n]:
            c.segment(seat(x, y, r, a, N), seat(x, y, r, b, N), color=GAMMA, width=(1.2, 0.9, 0.55)[j], layer=FILL)
        c.circle((x + 0.3 * r, y + 0.25 * r), 0.13, color=BAD, fill=None, width=1.3, layer=MARK)
        words(c, x, 0.95, f"{n} pairs")
    says(c, "simulated")


@figure("p10-13-which-came-first", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A straight line of the time difference in picoseconds against the distance from the middle, from minus 20 to 20 centimetres. It passes 67 at 1 centimetre and 667 at 10 centimetres. A stripe of 400 picoseconds in height leaves 6 centimetres on the axis.")
def which_first(c):
    """P10, Chapter 13, fig:pet-which-came-first."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.75, 1.45, 8.9, 6.3), (-20, 20), (-1400, 1400))
    p.axes((-20, -10, 0, 10, 20), (-1000, -500, 0, 500, 1000), "place on the line from its middle, cm", "how much earlier the right one is, ps", fy=lambda v: f"{v:g}")
    f = lambda x: 2 * x / 100 / 299792458 * 1e12
    assert round(f(1)) == 67
    lo, hi = 467, 867
    a, b = lo / f(1), hi / f(1)
    assert round(b - a, 1) == 6.0
    c.polygon([p.at(-20, lo), p.at(b, lo), p.at(b, hi), p.at(-20, hi)], fill=tint(SHINE, 0.75), color=None, layer=BACK)
    c.polygon([p.at(a, -1400), p.at(b, -1400), p.at(b, hi), p.at(a, hi)], fill=tint(SHINE, 0.75), color=None, layer=BACK)
    p.curve(f, color=GAMMA, width=2.0)
    p.squares([10], [f(10)])
    p.level(0, color=GREY, width=0.6)
    words(c, p.at(-19, 0)[0], p.at(0, 1010)[1], "400 ps unsure", pos="right", color="#B45309")
    words(c, p.at(13.8, 0)[0], p.at(0, -1000)[1], "6 cm", pos="right", color="#B45309")
    lines(c, 9.5, 5.3, ("The square: 10 cm", "to the right of the", "middle are 667 ps."))
    lines(c, 9.5, 3.3, ("1 cm is 67 ps.",))
    says(c, "computed")


@figure("p10-13-three-reasons-for-blur", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three cards. First: a nucleus and a crooked way of the positron to the meeting place. Second: two photons that miss a straight line by a small angle. Third: a detector with a width, and all lines inside it count as one.")
def blur(c):
    """P10, Chapter 13, fig:pet-blur."""
    page(c, FULL, 2.35)
    for k, head in enumerate(("the walk", "the angle", "the width")):
        card(c, 0.1 + 4.5 * k, 0.75, 4.35 + 4.5 * k, 5.8, color=PALE)
        bold(c, 2.22 + 4.5 * k, 5.35, head)
    c.circle((0.9, 2.6), 0.17, color=MOTHER, fill=MOTHER, layer=MARK)
    end = crooked(c, (1.05, 2.65), 15, 0.2, 21, first=0.4)
    c.circle(end, 0.15, color=INK, fill=SHINE, layer=MARK)
    c.arrow((0.9, 1.75), (end[0], 1.75), color=INK, width=1.0)
    c.arrow((end[0], 1.75), (0.9, 1.75), color=INK, width=1.0)
    words(c, 2.2, 1.25, "0.6 mm in the mean")
    x, y = 6.72, 3.2
    c.segment((4.85, y), (8.6, y), color=GREY, width=0.8, dash="dashed")
    wave(c, (x, y), (4.9, y))
    wave(c, (x, y), (8.5, y + 0.75))
    c.circle((x, y), 0.15, color=INK, fill=SHINE, layer=MARK)
    words(c, x, 2.2, "drawn much too large", color=GREY)
    words(c, x, 1.25, "1.9 mm in a ring of 80 cm")
    for s in range(-2, 3):
        rect(c, 12.35, 2.95 + 0.62 * s - 0.28, 12.95, 2.95 + 0.62 * s + 0.28, color=GAMMA if s == 0 else GREY, fill=tint(GAMMA, 0.6) if s == 0 else "#E5E7EB")
    for v in (-0.22, 0.0, 0.22):
        c.segment((9.4, 2.95 - 1.2 * v), (12.35, 2.95 + v), color=GAMMA, width=1.0)
    words(c, 11.2, 1.25, "about 4 mm")
    says(c, "drawn, not to scale")


@figure("p10-13-check-true-or-chance-pair", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Three rings with pairs of clicks. A: two photons fly from one spot in opposite directions, and the dashed line passes through the spot. B: one photon changes its direction on the way, and the dashed line passes beside the spot. C: two spots, and from each of them only one photon arrives, so the dashed line passes neither.")
def true_or_chance(c):
    """P10, Chapter 13, fig:pet-true-or-chance."""
    page(c, FULL, 2.45)
    r, y = 1.75, 3.55
    for j, tag in enumerate("ABC"):
        x = 2.25 + 4.48 * j
        c.text((x - 1.75, 5.75), r"\textbf{" + tag + "}", size="large")
        if tag == "A":
            a, b = 3, 23
            s = [(0.0, 0.0)]
            p, q = seat(x, y, r, a, N), seat(x, y, r, b, N)
            m = (x + 0.35 * (p[0] - x), y + 0.35 * (p[1] - y))
            wave(c, m, p)
            wave(c, m, q)
            dots = [m]
        elif tag == "B":
            a, b = 34, 16
            p, q = seat(x, y, r, a, N), seat(x, y, r, b, N)
            m = (x + 0.3, y + 0.75)
            u = np.array(m) - np.array(q)
            turn = np.array(m) + 0.42 * u
            wave(c, m, q)
            wave(c, m, tuple(turn), arrow="")
            wave(c, tuple(turn), p, color="#4D7C0F")
            c.circle(tuple(turn), 0.09, color=INK, fill=INK, layer=MARK)
            dots = [m]
        else:
            a, b = 36, 14
            p, q = seat(x, y, r, a, N), seat(x, y, r, b, N)
            m, n = (x + 0.55, y + 0.35), (x - 0.75, y - 0.55)
            wave(c, m, p)
            wave(c, n, q)
            dots = [m, n]
        ring(c, x, y, r, N, 0.25, lit=(a, b))
        c.segment(p, q, color=INK, width=1.2, dash="dashed", layer=LABEL)
        for d in dots:
            c.circle(d, 0.14, color=INK, fill=SHINE, width=0.9, layer=LABEL)
    says(c, "drawn by us")
