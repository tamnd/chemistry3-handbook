"""I3, Chapter 10: molecules in a box, the complex in space, the idea of a fast mixer and the two faces. fig:hyg-wait, fig:hyg-red-complex, fig:hyg-halpern,
fig:hyg-faces, fig:hyg-quarters. The places of the complex are from COD record 4102955 (public domain), without hydrogen."""

import math

from _i3 import CARBON, CHLORINE, EMPTY, GIFT, HYDROGEN, METAL, OTHER, PHOSPHINE, SHORE, cross, hook, page, panel, say
from _i3_complex import add, draw, laid
from _i3_numbers import IRIDIUM
from chb.figlib import FULL, figure, particles, tint


def ethene():
    r, t = particles.radius, particles.TOUCH
    half = t * r("C")
    out = [("C", -half, 0.0), ("C", half, 0.0)]
    d = t * (r("C") + r("H"))
    for s in (-1, 1):
        for u in (-1, 1):
            out.append(("H", s * (half + d * math.cos(math.radians(60))), u * d * math.sin(math.radians(60))))
    return {"C2H4": out}


@figure("i3-10-hydrogen-and-alkene-wait", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="A closed box with eight molecules of hydrogen and eight molecules of ethene, apart from each other and in no order.")
def wait(c):
    page(c, FULL, 2.4)
    shapes = ethene()
    v = particles.box(c, 0.2, 0.2, 9.4, 5.9)
    particles.fill(c, v, {"H2": 8, "C2H4": 8}, r=0.34, seed=4, shapes=shapes)
    particles.molecule(c, (10.6, 4.3), "H2", r=0.34)
    say(c, 11.65, 4.3, "hydrogen", pos="right")
    particles.molecule(c, (10.6, 2.6), "C2H4", r=0.34, shapes=shapes)
    say(c, 11.65, 2.6, "ethene", pos="right")
    particles.not_to_scale(c, (11.5, 0.7))


@figure("i3-10-rhodium-with-three-phosphines", size=(FULL, 2.95), aspect="auto", kind="molecule-3d",
        alt="A metal atom in the middle with chlorine and three phosphorus atoms round it in a bent square. Each phosphorus atom carries three rings of six carbon atoms. The rings "
            "crowd each other.")
def complex_(c):
    page(c, FULL, 2.95)
    at = [p for _, p in IRIDIUM[0]]
    mol = laid(IRIDIUM, (0, 0, 0), add(at[3], at[4], -1), add(at[2], at[1], -1))
    draw(c, (4.6, 3.55), mol, turn=18, tilt=14, scale=0.6, letters=("Cl", "P"), stick=2.2)
    for k, (hue, words) in enumerate(((METAL, "metal (Ir here, Rh in the red one)"), (CHLORINE, "chlorine"), (PHOSPHINE, "phosphorus"), (CARBON, "carbon, in rings of six"))):
        y = 5.0 - 0.75 * k
        c.circle((8.35, y), 0.17, fill=tint(hue, 0.62), color=hue, width=1.2)
        say(c, 8.7, y, words, pos="right", size="small")
    say(c, 8.2, 1.7, "no hydrogen atoms drawn", pos="right", size="small", color="mutedtext")


@figure("i3-10-halpern-1970s", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Two liquids in two pistons are pushed together and mix at one point. They run on through a tube. A beam of light goes through the tube to an eye of an instrument, and a curve of the light "
            "against time stands beside it.")
def halpern(c):
    page(c, FULL, 2.5)
    hues = (OTHER, HYDROGEN)
    for y, words, hue in ((4.75, "the complex", hues[0]), (1.95, "hydrogen, dissolved", hues[1])):
        c.path([(1.0, y - 0.42), (3.6, y - 0.42), (3.6, y + 0.42), (1.0, y + 0.42)], color=METAL, width=1.4, fill="white")
        c.path([(1.9, y - 0.4), (3.58, y - 0.4), (3.58, y + 0.4), (1.9, y + 0.4)], color=None, fill=tint(hue, 0.55), closed=True)
        c.segment((1.9, y - 0.4), (1.9, y + 0.4), color=METAL, width=3.0)
        c.arrow((0.25, y), (1.8, y), color=METAL, width=2.0)
        say(c, 2.0, y + 0.75 if y > 3 else y - 0.75, words)
        c.path([(3.6, y), (4.55, y), (4.55, 3.35)], color=METAL, width=5.5)
        c.path([(3.6, y), (4.55, y), (4.55, 3.35)], color=tint(hue, 0.55), width=3.6)
    c.segment((4.55, 3.35), (8.6, 3.35), color=METAL, width=5.5)
    c.segment((4.55, 3.35), (8.6, 3.35), color="#F3C9A8", width=3.6)
    c.circle((4.55, 3.35), 0.22, fill="#F3C9A8", color=METAL, width=1.4)
    say(c, 4.95, 3.85, "they mix", pos="right")
    c.arrow((5.2, 2.95), (6.2, 2.95), color=METAL, width=1.2)
    x = 7.6
    c.circle((x, 1.25), 0.3, fill="#FDE68A", color="#B45309", width=1.3)
    say(c, x, 0.62, "light")
    c.arrow((x, 1.6), (x, 5.05), color="#B45309", width=1.4)
    c.rounded_rect(x - 0.45, 5.1, x + 0.45, 5.55, 0.08, color=METAL, width=1.3, fill=tint(METAL, 0.7))
    say(c, x, 5.9, "instrument")
    c.arrow((9.9, 1.4), (13.2, 1.4), color="ink", width=1.0)
    c.arrow((9.9, 1.4), (9.9, 5.1), color="ink", width=1.0)
    say(c, 13.2, 0.95, "time", pos="left")
    say(c, 9.8, 5.45, "colour that is left", pos="right")
    for k, hue in ((1.9, GIFT), (0.6, OTHER)):
        c.path([(9.95 + 3.0 * t / 40, 1.5 + 3.2 * math.exp(-k * 3.0 * t / 40)) for t in range(41)], color=hue, width=2.0)
    say(c, 10.95, 3.72, "with phosphine", pos="right", size="small", color=OTHER)


def benzene(c, p, r=0.42, hue=METAL):
    pts = [(p[0] + r * math.cos(math.radians(60 * k + 30)), p[1] + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    c.path(pts, color=hue, width=1.8, closed=True)
    c.circle(p, 0.6 * r, color=hue, width=1.2)


@figure("i3-10-two-faces-of-an-alkene", size=(FULL, 2.65), aspect="auto", kind="structure",
        alt="The alkene 2-phenylbut-1-ene from its two faces. From above the way from the benzene ring to the ethyl group and to the CH2 end goes with the clock, and hydrogen on this face "
            "gives the S hand. From below it goes against the clock, and hydrogen on this face gives the R hand.")
def faces(c):
    page(c, FULL, 2.65)
    for x0, title, up, hand, words in ((0.1, "from above", 1, "S", "with the clock"), (6.88, "from below", -1, "R", "against the clock")):
        panel(c, x0, 0.1, x0 + 6.48, 6.62, title)
        o = (x0 + 2.75, 3.65)
        end = (o[0] + 1.5, o[1])
        ph = (o[0] - 0.75, o[1] - 1.3 * up)
        et = (o[0] - 0.75, o[1] + 1.3 * up)
        for d in (-0.07, 0.07):
            c.segment((o[0], o[1] + d), (end[0], end[1] + d), color=METAL, width=1.9)
        c.segment(o, (o[0] - 0.55, o[1] - 0.95 * up), color=METAL, width=1.9)
        benzene(c, ph)
        c.segment(o, (o[0] - 0.55, o[1] + 0.95 * up), color=METAL, width=1.9)
        say(c, et[0] - 0.05, et[1] - 0.05 * up, r"$\mathrm{C_2H_5}$")
        say(c, end[0] + 0.1, end[1], r"$\mathrm{CH_2}$", pos="right")
        c.circle(o, 0.08, fill=METAL, color=METAL, width=1.0)
        r = 0.62
        a = [(-100 - 6 * k) if up > 0 else (100 + 6 * k) for k in range(29)]                        # from the ring past the ethyl group toward CH2
        pts = [(o[0] + r * math.cos(math.radians(t)), o[1] + r * math.sin(math.radians(t))) for t in a]
        c.path(pts[:-2], color=OTHER, width=1.4)
        c.arrow(pts[-4], pts[-1], color=OTHER, width=1.4)
        say(c, x0 + 3.24, 1.2, "ring, ethyl, end: " + words, color=OTHER, size="small")
        say(c, x0 + 3.24, 0.6, rf"hydrogen on this face: \emph{{{hand}}}", color=HYDROGEN)


@figure("i3-10-hand-on-the-metal", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Two pictures of a metal with four quarters round it. The quarter above on the left and the one below on the right are full. In the left picture the large group of the alkene lies in "
            "a free quarter. In the right picture the alkene lies with its other face, and the large group runs into a full quarter.")
def quarters(c):
    page(c, FULL, 2.45)
    for x0, title, side in ((0.1, "one face", 1), (6.88, "the other face", -1)):
        panel(c, x0, 0.1, x0 + 6.48, 6.12, title)
        o, r = (x0 + 3.24, 2.9), 2.2
        for sx, sy, full in ((-1, 1, True), (1, 1, False), (1, -1, True), (-1, -1, False)):
            x, y = sorted((o[0], o[0] + sx * r)), sorted((o[1], o[1] + sy * r))
            c.rounded_rect(x[0] + 0.04, y[0] + 0.04, x[1] - 0.04, y[1] - 0.04, 0.12, color=PHOSPHINE if full else SHORE, width=1.2 if full else 0.8,
                           fill=tint(PHOSPHINE, 0.55) if full else "white", dash="solid" if full else "dashed")
            say(c, o[0] + sx * 1.62, o[1] + sy * 1.9, "full" if full else "free", size="small", color=PHOSPHINE if full else EMPTY)
        c.circle(o, 0.42, fill=tint(METAL, 0.6), color=METAL, width=1.3)
        for d in (-0.08, 0.08):
            c.segment((o[0] - 0.7, o[1] + d), (o[0] + 0.7, o[1] + d), color="ink", width=2.0)
        q = (o[0] + side * 0.7, o[1])
        big = (o[0] + side * 1.22, o[1] + 0.95)
        c.segment(q, big, color="ink", width=2.0)
        c.circle(big, 0.42, fill="#FDE68A", color="#B45309", width=1.4)
        say(c, *big, "large", size="footnotesize")
        c.segment(q, (q[0] + side * 0.45, q[1] - 0.5), color="ink", width=2.0)
        (hook if side > 0 else cross)(c, x0 + 6.0, 0.55, 0.2)
