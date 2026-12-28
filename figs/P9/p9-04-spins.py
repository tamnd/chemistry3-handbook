"""P9, Chapter 4: two orbitals, two electrons, two orders of the spins. The arrows are a shorthand for the states."""

from _p9_aft import NIGHT, SEA, box, glowing, night, orbital, spin
from _p9_jab import BAD, DONE, FILL, FULL, GLOW, GREY, HEAT, INK, SPIN, Plot, ball, bold, card, figure, heat, light, math, page, rows, state, tint, turn, words

COLOURS = "real"
PER_CM = 0.0119626565638697              # kJ/mol for one 1/cm


@figure("p9-04-three-views-triplet", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three fields. What you see: a tube of clear hard glass that shines blue-green in a dark room. In one molecule: an excited molecule with a star, its grey neighbours stand in rows around it. On paper: two boxes above one another, one arrow in each, and both arrows point up.")
def views(c):
    """P9, Chapter 4, fig:aft-three-views."""
    page(c, FULL, 2.7)
    for k, s in enumerate(("what you see", "in one molecule", "on paper")):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 6.75)
        words(c, x + 2.15, 6.35, bold(s))
    night(c, 0.35, 1.3, 4.15, 5.95)
    pts = [(1.75, 5.3), (1.75, 2.35), (1.87, 2.05), (2.25, 1.9), (2.63, 2.05), (2.75, 2.35), (2.75, 5.3)]
    c.polygon([(1.75, 4.4), (1.75, 2.35), (1.87, 2.05), (2.25, 1.9), (2.63, 2.05), (2.75, 2.35), (2.75, 4.4)], fill=SEA, color=None)
    glowing(c, pts, SEA)
    words(c, 2.25, 0.7, "a frozen glass that shines")
    for i in range(4):
        for j in range(4):
            x, y = 5.25 + 0.97 * i, 1.75 + 1.18 * j
            if (i, j) == (1, 2):
                ball(c, x + 0.05, y, 0.42, excited=True)
            else:
                ball(c, x + 0.12 * ((i + j) % 2), y, 0.3)
    words(c, 6.7, 0.7, "the neighbours stand still")
    for y, s in ((4.6, "upper orbital"), (2.5, "lower orbital")):
        orbital(c, 10.1, y, "u", side=1.15, hue=SPIN)
        words(c, 10.85, y, s, pos="right")
    words(c, 11.15, 0.7, "two arrows, the same way", color=SPIN)


@figure("p9-04-same-orbitals-other-spin", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three fields, each with a lower box and an upper box. S0: two arrows in the lower box, one up and one down, and the upper box is empty. S1: one arrow up in the lower box, one arrow down in the upper box. T1: one arrow up in the lower box and one arrow up in the upper box.")
def same(c):
    """P9, Chapter 4, fig:aft-same-orbitals."""
    page(c, FULL, 2.6)
    for k, (name, low, high, s, hue) in enumerate((("S$_0$", "ud", "", "both below, opposite", INK), ("S$_1$", "u", "d", "one above, opposite", GLOW), ("T$_1$", "u", "u", "one above, equal", SPIN))):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 6.5, color=hue, width=1.2)
        words(c, x + 2.15, 6.0, bold(name), color=hue, size="large")
        orbital(c, x + 2.15, 4.4, high, side=1.25, hue=hue)
        orbital(c, x + 2.15, 2.3, low, side=1.25, hue=hue)
        words(c, x + 2.15, 0.7, s, color=hue)


@figure("p9-04-why-lower", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Top left: opposite spins, a wide cloud around a nucleus with two electrons close to each other. Top right: equal spins, a narrower cloud, and each electron has a white hole around it. Below, bars for helium, triplet minus singlet, in electronvolts: motion plus 0.80, pull of the nucleus minus 2.10, push of the electrons plus 0.50, together minus 0.80.")
def lower(c):
    """P9, Chapter 4, fig:aft-why-lower. The four numbers are those of Q1, sec:spi-who-lowers."""
    parts = (("motion of the electrons", 0.80, GREY), ("pull of the nucleus", -2.10, DONE), ("push of the electrons", 0.50, BAD), ("together", -0.80, SPIN))
    assert abs(sum(v for _, v, _ in parts[:3]) - parts[3][1]) < 0.006
    page(c, FULL, 3.6)
    for x, r, name, hue, eq in ((3.4, 1.45, "opposite spins, singlet", GLOW, False), (10.0, 1.12, "equal spins, triplet", SPIN, True)):
        y = 6.55
        for q, k in ((1.0, 0.88), (0.68, 0.74), (0.36, 0.55)):
            c.circle((x, y), q * r, fill=tint(hue, k), color=None)
        c.circle((x, y), r, color=hue, width=0.9)
        words(c, x, 8.75, bold(name), color=hue)
        spots = ((-0.55, 0.42), (0.52, -0.5)) if eq else ((-0.62, 0.3), (-0.12, 0.62))
        for n, (u, v) in enumerate(spots):
            if eq:
                c.circle((x + u, y + v), 0.42, fill="white", color=hue, width=0.8, dash="dashed")
            spin(c, x + u, y + v, eq or n == 0, h=0.5, width=1.6)
        c.circle((x, y), 0.12, fill=BAD, color=BAD)
    words(c, 5.05, 6.85, "wide cloud", pos="right")
    words(c, 11.35, 6.85, "each has a hole,", pos="right")
    words(c, 11.35, 6.4, "narrow cloud", pos="right")
    f = Plot(c, (4.7, 0.95, 12.9, 4.3), (-2.4, 1.2), (0, 4))
    f.axes(xticks=(-2, -1, 0, 1), left=False)
    words(c, 8.8, 0.22, "triplet minus singlet for helium, eV")
    a, b = f.at(0, 0), f.at(0, 4)
    c.segment(a, b, color=INK, width=0.9)
    for n, (name, v, hue) in enumerate(parts):
        p, q = f.at(0, 3.86 - n), f.at(v, 3.14 - n)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(hue, 0.45), color=hue, width=1.0)
        words(c, 0.2, (p[1] + q[1]) / 2, bold(name) if n == 3 else name, pos="right", color=hue)
        words(c, q[0] + (0.12 if v > 0 else -0.12), (p[1] + q[1]) / 2, ("$+$" if v > 0 else "$-$") + f"{abs(v):.2f}", pos="right" if v > 0 else "left")


@figure("p9-04-singlet-triplet-gap", size=(FULL, 3.1), aspect="auto", kind="energy-profile",
        alt="Three pairs of levels on one scale in electronvolts. The triplets stand on one line. The singlet lies 2.018 above it for carbon monoxide, 0.56 for NPB and 0.29 for (BzP)PB. A dotted line close to the bottom shows 0.026, a warm push at 25 degrees Celsius.")
def gap(c):
    """P9, Chapter 4, fig:aft-gap."""
    page(c, FULL, 3.1)
    f = Plot(c, (1.2, 0.85, 13.2, 7.2), (0, 3), (-0.15, 2.3))
    f.axes(yticks=(0, 0.5, 1, 1.5, 2), ylabel="energy above T$_1$, eV", bottom=False)
    f.level(0.0256926, color=HEAT, dash="dotted", width=1.3)
    words(c, 4.1, f.at(0, 0.026)[1] + 0.27, "one $k_\\mathrm{B}T$ at 25 °C", pos="right", color=HEAT)
    for k, (name, v) in enumerate((("carbon monoxide", 2.018), ("NPB, a film", 0.56), ("(BzP)PB, a film", 0.29))):
        x0, x1 = f.at(k + 0.15, 0)[0], f.at(k + 0.62, 0)[0]
        y0, y1 = f.at(0, 0)[1], f.at(0, v)[1]
        c.segment((x0, y0), (x1, y0), color=SPIN, width=2.4)
        c.segment((x0, y1), (x1, y1), color=GLOW, width=2.4)
        c.arrow(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), color=GREY, width=1.0)
        c.arrow(((x0 + x1) / 2, y1), ((x0 + x1) / 2, y0), color=GREY, width=1.0)
        words(c, x1 + 0.12, y1, "S$_1$", pos="right", color=GLOW)
        words(c, x1 + 0.12, y0 - 0.22, "T$_1$", pos="right", color=SPIN)
        words(c, (x0 + x1) / 2 + 0.15, max((y0 + y1) / 2, y0 + 0.42), f"{v:g}", pos="right")
        words(c, (x0 + x1) / 2, 0.3, name)


@figure("p9-04-check-which-is-triplet", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four pictures, each with a lower and an upper line for two orbitals. A: two arrows on the lower line, one up and one down. B: one arrow up on each line. C: two arrows up on the lower line. D: one arrow up on the lower line and one arrow down on the upper line.")
def which(c):
    """P9, Chapter 4, fig:aft-check-triplet."""
    page(c, FULL, 2.1)
    for k, (s, low, high) in enumerate((("A", "ud", ""), ("B", "u", "u"), ("C", "uu", ""), ("D", "u", "d"))):
        x = 0.1 + 3.33 * k
        card(c, x, 0.1, x + 3.2, 5.2)
        words(c, x + 0.4, 4.75, bold(s), size="large")
        for y, spins in ((1.25, low), (3.3, high)):
            c.segment((x + 0.8, y - 0.42), (x + 2.4, y - 0.42), color=INK, width=2.2)
            for n, q in enumerate(spins):
                spin(c, x + 1.6 + (0 if len(spins) == 1 else 0.32 * (2 * n - 1)), y + 0.02, q == "u", h=0.76)


@figure("p9-04-oxygen-has-two-lonely-spins", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="Three levels of the oxygen molecule on one scale. At the bottom, zero: two boxes side by side with one arrow each, both up. At 94.3 kilojoules per mole: both arrows in the left box, one up and one down, and the right box is empty. At 157.0: one arrow in each box, one up and one down.")
def oxygen(c):
    """P9, Chapter 4, fig:aft-oxygen. The two levels are 7882.4 and 13120.9 per centimetre."""
    e1, e2 = 7882.4 * PER_CM, 13120.9 * PER_CM
    assert round(e1, 1) == 94.3 and round(e2, 1) == 157.0
    page(c, FULL, 3.0)
    f = Plot(c, (1.2, 0.75, 13.2, 6.3), (0, 1), (0, 160))
    f.axes(yticks=(0, 50, 100, 150), bottom=False)
    words(c, 0.2, 7.2, "energy above the oxygen of the air, kJ/mol", pos="right")
    for v, a, b, name, more, hue in ((0, "u", "u", "the oxygen of the air", "a triplet, not excited", SPIN), (e1, "ud", "", "singlet oxygen", f"{e1:.1f} kJ/mol", GLOW), (e2, "u", "d", "a second singlet", f"{e2:.1f} kJ/mol", INK)):
        y = f.at(0, v)[1]
        c.segment((1.6, y), (4.6, y), color=hue, width=2.6)
        orbital(c, 5.7, y, a, side=1.05, hue=hue)
        orbital(c, 6.75, y, b, side=1.05, hue=hue)
        words(c, 7.8, y + 0.25, bold(name), pos="right", color=hue)
        words(c, 7.8, y - 0.25, more, pos="right")


def molecule(c, x, y, boxes, name, hue, wide=1.9, tall=2.9):
    """A molecule with its boxes: a list of (dx, dy, spins)."""
    c.rounded_rect(x - wide / 2, y - tall / 2, x + wide / 2, y + tall / 2, 0.3, color=hue, width=1.3, fill=tint(hue, 0.93), layer=FILL)
    for dx, dy, s in boxes:
        orbital(c, x + dx, y + dy, s, side=0.78)
    words(c, x, y + tall / 2 + 0.3, name, color=hue)


@figure("p9-04-spins-change-partners", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="Three steps. Step 1: a molecule with one arrow up in each of two boxes above one another, and an oxygen molecule with one arrow down in each of two boxes side by side. Step 2: the upper arrow of the molecule goes to the oxygen, and one arrow of the oxygen goes to the lower box of the molecule. Step 3: the molecule has an up and a down arrow in its lower box, and the oxygen has an up and a down arrow in one box. In each step two arrows point up and two down.")
def partners(c):
    """P9, Chapter 4, fig:aft-partners."""
    page(c, FULL, 3.0)
    steps = (("1. They come near", (("u", "u"), ("d", "d")), ("$^3$M$^*$", "$^3$O$_2$"), SPIN), ("2. Two electrons cross", (("u", "u"), ("d", "d")), ("M", "O$_2$"), GREY), ("3. Everyone has a partner", (("ud", ""), ("ud", "")), ("$^1$M", "$^1$O$_2$"), GLOW))
    for k, (head, (m, o), names, hue) in enumerate(steps):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 7.5)
        words(c, x + 2.15, 7.05, bold(head))
        near = 0.0 if k != 1 else 0.12
        xm, xo = x + 1.0 + near, x + 3.2 - near
        molecule(c, xm, 4.0, ((0, 0.7, m[1]), (0, -0.7, m[0])), names[0], hue, wide=1.4)
        molecule(c, xo, 4.0, ((-0.39, 0, o[0]), (0.39, 0, o[1])), names[1], hue)
        if k == 1:
            c.arrow((xm + 0.05, 5.2), (xo + 0.1, 4.45), color=SPIN, width=1.6)
            c.arrow((xo - 0.55, 3.55), (xm + 0.42, 3.05), color=GLOW, width=1.6)
        ups = sum(s.count("u") for s in (*m, *o))
        downs = sum(s.count("d") for s in (*m, *o))
        assert (ups, downs) == (2, 2)
        words(c, x + 2.15, 1.6, f"up: {ups}, down: {downs}")
        words(c, x + 2.15, 0.85, ("two triplets", "no arrow turns over", "two singlets")[k], color=hue)


@figure("p9-04-problem-boxes-to-a-map", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three pictures with an upper and a lower box. P: one arrow up in the lower box and one arrow down in the upper box. Q: one arrow up and one arrow down in the lower box. R: one arrow up in each box. Below stand three energies without a place: 0, 2.10 and 2.55 electronvolts.")
def boxes(c):
    """P9, Chapter 4, fig:aft-problem-boxes."""
    page(c, FULL, 2.4)
    for k, (s, low, high) in enumerate((("P", "u", "d"), ("Q", "ud", ""), ("R", "u", "u"))):
        x = 0.1 + 4.45 * k
        card(c, x, 1.35, x + 4.3, 6.0)
        words(c, x + 0.45, 5.5, bold(s), size="large")
        orbital(c, x + 2.15, 4.85, high, side=1.15)
        orbital(c, x + 2.15, 2.5, low, side=1.15)
    for x, s in ((2.9, "2.10 eV"), (6.73, "0 eV"), (10.6, "2.55 eV")):
        card(c, x - 0.95, 0.15, x + 0.95, 0.95, color=GREY)
        words(c, x, 0.55, s)


@figure("p9-04-summary-spin-keeps-time", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four fields. The other order: two boxes with opposite arrows for S1 and two boxes with equal arrows for T1, which stands lower. A door with a gap: a door that is open by a small slit with light in it. A wait: a clock face, with the words air and warmth end it. A trap: an electron in a hole under a band.")
def four(c):
    """P9, Chapter 4, fig:aft-summary."""
    page(c, FULL, 2.6)
    heads = ("the other order", "a door with a gap", "a wait", "a trap")
    foot = (("equal spins,", "lower energy"), ("the spin feels", "the orbit"), ("air and shaking", "can end it"), ("another waiting,", "heat ends it"))
    for k in range(4):
        x = 0.1 + 3.33 * k
        card(c, x, 0.1, x + 3.2, 6.5)
        words(c, x + 1.6, 6.05, bold(heads[k]))
        for j, s in enumerate(foot[k]):
            words(c, x + 1.6, 1.1 - 0.5 * j, s)
    for x, y, high, name, hue in ((0.95, 3.75, "d", "S$_1$", GLOW), (2.45, 3.1, "u", "T$_1$", SPIN)):
        orbital(c, x, y + 1.0, high, side=0.8, hue=hue)
        orbital(c, x, y, "u", side=0.8, hue=hue)
        words(c, x, y - 0.72, name, color=hue)
    x = 5.03
    c.polygon([(x - 0.75, 1.9), (x + 0.75, 1.9), (x + 0.75, 5.4), (x - 0.75, 5.4)], fill="#FDE68A", color=INK, width=1.8)
    c.polygon([(x - 0.75, 1.9), (x + 0.5, 1.72), (x + 0.5, 5.58), (x - 0.75, 5.4)], fill="#C9A27A", color=INK, width=1.2)
    c.circle((x + 0.3, 3.6), 0.08, fill=INK, color=INK)
    x = 8.36
    c.circle((x, 3.65), 1.35, color=SPIN, width=1.8)
    for n in range(12):
        a = math.pi * n / 6
        c.segment((x + 1.15 * math.sin(a), 3.65 + 1.15 * math.cos(a)), (x + 1.3 * math.sin(a), 3.65 + 1.3 * math.cos(a)), color=SPIN, width=1.2)
    c.segment((x, 3.65), (x, 4.6), color=INK, width=1.8)
    c.segment((x, 3.65), (x + 0.6, 3.3), color=INK, width=1.8)
    x = 10.09
    c.polygon([(x + 0.25, 4.7), (x + 2.95, 4.7), (x + 2.95, 5.4), (x + 0.25, 5.4)], fill=tint(GREY, 0.75), color=None)
    words(c, x + 1.6, 5.05, "band", color=INK)
    c.path([(x + 1.15, 4.7), (x + 1.15, 3.0), (x + 2.05, 3.0), (x + 2.05, 4.7)], color=INK, width=1.6)
    c.circle((x + 1.6, 3.22), 0.19, fill=SPIN, color=SPIN)
    c.arrow((x + 1.6, 3.5), (x + 1.6, 4.6), color=HEAT, width=1.5)
    c.segment((x + 0.4, 2.1), (x + 1.0, 2.1), color=GLOW, width=2.2)
    words(c, x + 1.15, 2.1, "centre", pos="right", color=GLOW)
