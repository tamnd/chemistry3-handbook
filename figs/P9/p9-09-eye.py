"""P9, Chapter 9: the pictures with molecules. The blink, the dye of the eye bent and straight, the pocket, the letters at the bonds, the switch with
two colours and its three shapes."""

from _p9_ret import (
    BACK,
    BENT,
    DONE,
    FULL,
    GREY,
    HEAT,
    INK,
    STRAIGHT,
    azo,
    bond,
    card,
    dye,
    figure,
    hue,
    math,
    np,
    page,
    photon,
    tint,
    turned,
    wavy,
    way,
    words,
)

COLOURS = "real"                         # light in its colours


def eye(c, x, y, r=1.0):
    """An eye from the side, cut open: the white, the lens, the back."""
    c.circle((x, y), r, color=INK, fill="#FBFAF6", width=1.2)
    a = np.linspace(-0.62 * math.pi, 0.62 * math.pi, 50)
    c.path([(x + 0.9 * r * math.cos(t), y + 0.9 * r * math.sin(t)) for t in a], color="#B4532A", width=2.6)
    c.polygon([(x - 0.74 * r + 0.13 * r * math.cos(t), y + 0.36 * r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fill=tint("#7DB7E8", 0.5), color=INK, width=0.9)
    for s in (-1, 1):
        c.segment((x - 0.93 * r, y + s * 0.34 * r), (x - 0.86 * r, y + s * 0.5 * r), color="#4B5563", width=2.4)


@figure("p9-09-opening-a-blink", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Left: an open eye in front of a page with lines, and green light goes into it. Right, in a large circle: the bent chain of the dye and the straight chain, with an arrow between them and the words 200 femtoseconds. Below: of 100 photons 65 turn a molecule and 35 do not.")
def opening(c):
    """P9, Chapter 9, fig:ret-opening."""
    page(c, FULL, 2.5)
    c.polygon([(0.2, 2.2), (0.85, 2.35), (0.85, 5.3), (0.2, 5.15)], fill="white", color=INK, width=1.0)
    for k in range(7):
        c.segment((0.3, 2.65 + 0.36 * k), (0.76, 2.75 + 0.36 * k), color=GREY, width=0.9)
    eye(c, 3.4, 3.8, 1.15)
    for y in (3.95, 3.65):
        photon(c, (1.0, y), (2.2, y), 510, 1.7)
    words(c, 3.4, 5.35, "an eye reads")
    c.segment((4.42, 4.1), (5.35, 5.2), color=GREY, width=0.8)
    c.segment((4.42, 3.6), (5.35, 1.85), color=GREY, width=0.8)
    card(c, 5.35, 1.6, 13.4, 5.95, color=GREY, fill="#FCFCFD", r=0.3)
    dye(c, 7.95, 3.95, False, 0.27)
    dye(c, 11.75, 3.7, True, 0.27)
    photon(c, (8.8, 4.35), (9.8, 4.35), 510, 2.0)
    words(c, 9.4, 5.45, "200 fs: one bond has turned", color=DONE)
    words(c, 7.0, 2.1, "bent, in the dark")
    words(c, 11.4, 2.1, "straight, after a photon")
    # a hundred photons
    x0, x1 = 0.6, 13.0
    m = x0 + 0.65 * (x1 - x0)
    c.polygon([(x0, 0.35), (m, 0.35), (m, 0.95), (x0, 0.95)], fill=tint(DONE, 0.62), color=DONE, width=1.0)
    c.polygon([(m, 0.35), (x1, 0.35), (x1, 0.95), (m, 0.95)], fill=tint(HEAT, 0.7), color=HEAT, width=1.0)
    words(c, (x0 + m) / 2, 0.65, "of 100 photons 65 turn a molecule")
    words(c, (m + x1) / 2, 0.65, "35 come back bent")


@figure("p9-09-three-views-retinal", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Left: an eye that looks at a page. Middle: the chain of the dye bent above and straight below, with the bond that turns on a light band. Right: the two names 11-cis and all-trans with an arrow and h nu between them.")
def views(c):
    """P9, Chapter 9, fig:ret-three-views."""
    page(c, FULL, 2.5)
    c.polygon([(0.25, 2.6), (0.75, 2.75), (0.75, 5.0), (0.25, 4.85)], fill="white", color=INK, width=1.0)
    for k in range(5):
        c.segment((0.34, 3.05 + 0.36 * k), (0.66, 3.14 + 0.36 * k), color=GREY, width=0.9)
    photon(c, (0.95, 3.85), (1.75, 3.85), 510, 1.7)
    eye(c, 2.75, 3.85, 0.95)
    words(c, 1.9, 0.5, "you read")
    dye(c, 7.35, 4.75, False, 0.33)
    dye(c, 7.35, 2.1, True, 0.33)
    way(c, (6.7, 3.75), (6.7, 3.05), color=DONE, width=1.8)
    words(c, 6.8, 0.5, "one bond has turned")
    words(c, 11.7, 4.9, "11-\\textit{cis}, $\\mathrm{C_{20}H_{28}O}$")
    photon(c, (11.7, 4.45), (11.7, 2.75), 498, 2.0)
    words(c, 11.9, 3.65, "$h\\nu$, 498 nm", pos="right", color=hue(498))
    words(c, 11.7, 2.3, "all-\\textit{trans}, $\\mathrm{C_{20}H_{28}O}$")
    words(c, 11.7, 0.5, "an equation with light")
    for x in (3.95, 9.65):
        c.segment((x, 0.9), (x, 5.9), color="#D1D5DB", width=0.8)


@figure("p9-09-bent-and-straight", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="The chain of the dye twice, from the same place. Above it is bent at the bond 11-12, and the ring is 10.0 angstroms from the other end. Below it is straight, and the distance is 11.1 angstroms.")
def both(c):
    """P9, Chapter 9, fig:ret-bent-straight."""
    page(c, FULL, 2.6)
    for y, straight, name, color in ((4.85, False, "in the dark: bent", BENT), (1.95, True, "after the turn: straight", STRAIGHT)):
        q = dye(c, 6.1, y, straight, 0.52, width=1.6)
        p = turned(180 if straight else 41)
        far = float(np.linalg.norm(p[2] - p[17]))
        assert abs(far - (11.12 if straight else 10.02)) < 0.01
        c.segment(q[2], q[17], color=color, width=1.1, dash="dashed")
        words(c, 10.0, y + 0.5, "\\textbf{" + name + "}", pos="right", color=color)
        words(c, 10.0, y - 0.05, f"ring to end: {far:.1f} \\AA", pos="right")
        words(c, q[13][0] - 0.02, q[13][1] + 0.3, "11")
        words(c, q[14][0] + 0.12, q[14][1] + (0.32 if not straight else -0.66), "12")
    words(c, 10.0, 3.4, "band: the bond that turns", pos="right", color=GREY)


@figure("p9-09-what-the-protein-holds", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two sketches of a ring that stands for the pocket of the protein. Left the bent dye fits into it. Right the straight dye presses on the wall, and the wall gives way there.")
def pocket(c):
    """P9, Chapter 9, fig:ret-pocket."""
    page(c, FULL, 2.35)
    for x, straight in ((3.25, False), (9.95, True)):
        a = np.linspace(math.radians(-150), math.radians(170), 90)
        pts = []
        for t in a:
            r = 1.0 + (0.17 * math.exp(-((t + 0.12) / 0.33) ** 2) if straight else 0.0)
            pts.append((x + 2.65 * r * math.cos(t), 3.35 + 1.75 * r * math.sin(t)))
        c.path(pts, color=tint("#0E7490", 0.45), width=7.0, layer=BACK)
        q = dye(c, x + 0.62, 3.5, straight, 0.33, width=1.5)
        end = q[17]
        wall = pts[int(np.argmin([math.dist(p, end) for p in pts]))]
        c.segment(end, wall, color="#0353C9", width=1.6)
        words(c, x, 0.95, "before: it fits" if not straight else "after: it presses on the wall", color=INK if not straight else DONE)
        words(c, x, 0.4, "taut at the bond 11-12" if not straight else "the protein gives way, step by step", color=GREY)
    photon(c, (6.15, 3.4), (7.05, 3.4), 498, 2.2)
    words(c, 6.6, 3.8, "200 fs", color=hue(498))
    words(c, 3.4, 5.6, "wall of the pocket", color="#0E7490")
    words(c, 10.1, 5.6, "a sketch", color=GREY)


@figure("p9-09-check-which-bond", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two chains of nine atoms with eight letters at their bonds. Above, before the photon, the chain is bent at the bond e, which is a double bond. Below, after the photon, the chain is straight.")
def which(c):
    """P9, Chapter 9, fig:ret-check-bond."""
    page(c, FULL, 2.3)
    s = 1.12

    def chain(x, y, bend):
        d, a, p = [], math.radians(30), [np.array([x, y])]
        up = 1
        for k in range(8):
            if bend and k == 5:
                up = -up                    # both neighbours of the fifth bond on one side
            t = up * a
            p.append(p[-1] + s * np.array([math.cos(t), math.sin(t)]))
            d.append(t)
            up = -up
        return p

    for y, bend, name in ((4.6, True, "before"), (1.0, False, "after")):
        p = chain(3.2, y, bend)
        if bend:                            # a bend by 60 degrees at the bond e: the second half goes on in another direction
            half, turn = p[5], math.radians(-60)
            p = p[:6] + [half + np.array([[math.cos(turn), -math.sin(turn)], [math.sin(turn), math.cos(turn)]]) @ (q - half) for q in chain(3.2, y, False)[6:]]
        for k in range(8):
            bond(c, p[k], p[k + 1], 2 if k % 2 == 0 else 1, width=1.5, side=(1 if k % 4 == 0 else -1) if k % 2 == 0 else 0)
            m, u = (p[k] + p[k + 1]) / 2, p[k + 1] - p[k]
            n = np.array([-u[1], u[0]]) / np.linalg.norm(u)
            words(c, *(m + 0.36 * (n if n[1] > 0 else -n) + (0.03, 0.08)), "\\textit{" + "abcdefgh"[k] + "}")
        words(c, 0.4, y + 0.25, "\\textbf{" + name + "}", pos="right")
    words(c, 0.4, 2.95, "one photon", pos="right", color=hue(498))
    photon(c, (2.35, 3.35), (2.35, 2.5), 498, 1.9)


@figure("p9-09-switch-with-two-colours", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Azobenzene, straight on the left and bent on the right. An arrow for light of 320 to 350 nm goes to the right, an arrow for light of 400 to 450 nm goes to the left, and a wavy arrow marked in the dark goes to the left as well.")
def two(c):
    """P9, Chapter 9, fig:ret-switch."""
    page(c, FULL, 2.4)
    e = azo(c, 3.0, 3.5, 180, 0.42)
    f = azo(c, 11.3, 2.6, 0, 0.42)
    for (p, q, _), text in ((e, "9.0 \\AA"), (f, "5.5 \\AA")):
        c.segment(p, q, color=GREY, width=1.0, dash="dashed")
        words(c, (p[0] + q[0]) / 2, max(p[1], q[1]) + 0.32 if text[0] == "5" else p[1] + 0.4, text, color=GREY)
    photon(c, (5.7, 4.75), (8.7, 4.75), 340, 2.2)
    words(c, 7.2, 5.15, "320 to 350 nm", color=hue(340))
    photon(c, (8.7, 3.45), (5.7, 3.45), 430, 2.2)
    words(c, 7.2, 3.85, "400 to 450 nm", color=hue(430))
    wavy(c, (8.7, 2.1), (5.7, 2.1), color=HEAT)
    words(c, 7.2, 1.65, "in the dark, slowly", color=HEAT)
    words(c, 3.0, 0.45, "straight, \\textit{trans}", color=STRAIGHT)
    words(c, 11.3, 0.45, "bent, \\textit{cis}", color=BENT)


@figure("p9-09-problem-three-shapes", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Three shapes P, Q and R of one switch of two rings. The distances of the far ends are 7.5, 9.1 and 5.5 angstroms.")
def shapes(c):
    """P9, Chapter 9, fig:ret-problem-shapes."""
    page(c, FULL, 2.1)
    for x, y, angle, name, want in ((2.4, 2.3, 90, "P", 7.5), (6.9, 2.75, 180, "Q", 9.1), (11.3, 1.85, 0, "R", 5.5)):
        p, q, far = azo(c, x, y, angle, 0.36)
        assert abs(far - want) < 0.05, far
        c.segment(p, q, color=GREY, width=1.0, dash="dashed")
        words(c, x, 4.85, "\\textbf{" + name + "}")
        words(c, x, 0.45, f"{far:.1f} \\AA")
