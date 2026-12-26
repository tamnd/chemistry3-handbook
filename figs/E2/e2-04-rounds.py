"""E2, Chapter 4: molecules of the ozone layer. The four reactions, two rooms with three doors, rounds with a helper, and where the chlorine sleeps."""

from _e2_04 import (
    AIR,
    FILL,
    FINE,
    FULL,
    GREY,
    HELPER,
    INK,
    LIGHT,
    STUFF,
    TEX,
    WATER,
    ball,
    card,
    ch,
    figure,
    half_ring,
    hollow_way,
    math,
    mix,
    np,
    page,
    photon,
    room,
    sun,
    tint,
    words,
)
from chb.figlib import models, molecules

COLOURS = "real"


def plus(c, x, y):
    words(c, x, y, "+", INK)


@figure("e2-04-four-reactions", size=(FULL, 3.4), kind="mechanism",
        alt="Four rows. Making: a photon meets O2, which becomes two single atoms O. Building: O and O2 meet, with a grey ball M beside them, and become O3; M flies away. Splitting: a photon meets O3, which becomes O2 and O. End: O and O3 become two O2.")
def four(c):
    page(c, FULL, 3.4)
    ys = (7.55, 5.4, 3.25, 1.1)
    names = (("making", "slow", LIGHT), ("building", "fast", INK), ("splitting", "fast", LIGHT), ("end", "slow", INK))
    for y, (name, speed, colour) in zip(ys, names, strict=True):
        card(c, 0.15, y - 0.98, 13.3, y + 0.98, color="muted", width=0.6)
        words(c, 0.45, y + 0.22, rf"\textbf{{{name}}}", colour, pos="right")
        words(c, 0.45, y - 0.28, speed, GREY, pos="right", size=FINE)
    r, up = 0.29, 0.2
    for y, name in ((ys[0], "O2"), (ys[2], "O3")):
        photon(c, (2.9, y + 0.65), (4.35, y + 0.28))
        ball(c, 5.1, y + up, name, r, name=True)
    ball(c, 3.5, ys[1] + up, "O", r, name=True)
    plus(c, 4.25, ys[1] + up)
    ball(c, 5.1, ys[1] + up, "O2", r, turn=20, name=True)
    plus(c, 5.95, ys[1] + up)
    ball(c, 6.6, ys[1] + up, "M", r)
    ball(c, 3.35, ys[3] + up, "O", r, name=True)
    plus(c, 4.05, ys[3] + up)
    ball(c, 5.1, ys[3] + up, "O3", r, name=True)
    for y in ys:
        c.arrow((7.3, y + up), (8.4, y + up), color=INK, width=1.5)
    for y, a, b in ((ys[0], "O", "O"), (ys[1], "O3", "M"), (ys[2], "O2", "O"), (ys[3], "O2", "O2")):
        ball(c, 9.6, y + up, a, r, name=True)
        plus(c, 10.6, y + up)
        ball(c, 11.6, y + up, b, r, name=True)
    c.arrow((12.05, ys[1] + 0.4), (12.95, ys[1] + 0.62), color=GREY, width=1.2)
    words(c, 11.6, ys[1] - 0.52, "carries energy away", GREY, size=FINE)


@figure("e2-04-ozone-model", size=(FULL, 2.1), kind="molecule-3d",
        alt="Left a ball and stick model of oxygen with two red atoms, 121 picometres apart. Right ozone, to the same scale: three red atoms in a bent row, with an angle of 117 degrees at the middle one and 128 picometres for each bond.")
def ozone(c):
    page(c, FULL, 2.1)
    k = 1.5
    models.molecule(c, molecules.structure("structures/oxygen.yaml"), turn=0, tilt=0, scale=k, at=(3.3, 2.75))
    at = [[1.0885, -0.6697, 0], [0, 0, 0], [-1.0885, -0.6697, 0]]
    spots = [(9.7 + a * k, 3.25 + b * k) for a, b, _ in at]
    for (u, v), side in ((spots[0], 1), (spots[2], -1)):     # two bonds that are alike: one full line and one dashed line each
        x, y = spots[1]
        d = math.hypot(u - x, v - y)
        nx, ny = -side * (v - y) / d * 0.1, side * (u - x) / d * 0.1
        c.segment((x + nx, y + ny), (u + nx, v + ny), color=INK, width=1.4)
        c.segment((x - nx, y - ny), (u - nx, v - ny), color=INK, width=1.4, dash="dashed")
    for q in spots:
        ch.molecule(c, q, "O", r=0.53, show="symbol")
    x, y = 3.3, 3.75
    for s in (-1, 1):
        c.segment((x + s * 0.6038 * k, 3.45), (x + s * 0.6038 * k, y + 0.1), color=GREY, width=0.6)
    c.arrow((x - 0.6038 * k, y), (x + 0.6038 * k, y), color=INK, width=0.9, both=True)
    words(c, x, y + 0.32, "121 pm")
    n = (-0.524, 0.852)                                      # out from the left bond
    p, q = ((9.7 + a * k + 0.85 * n[0], 3.25 + b * k + 0.85 * n[1]) for a, b, _ in (at[2], at[1]))
    c.arrow(p, q, color=INK, width=0.9, both=True)
    words(c, (p[0] + q[0]) / 2 - 0.1, (p[1] + q[1]) / 2 + 0.35, "128 pm", pos="left")
    a = np.radians(np.linspace(211.6, 328.4, 30))
    c.path([(9.7 + 0.85 * math.cos(t), 3.25 + 0.85 * math.sin(t)) for t in a], color=STUFF, width=1.2)
    words(c, 9.7, 2.0, r"117$^\circ$", STUFF)
    words(c, 3.3, 0.55, r"oxygen, $\mathrm{O_2}$")
    words(c, 9.7, 0.55, r"ozone, $\mathrm{O_3}$", STUFF)


@figure("e2-04-fast-pair-slow-pair", size=(FULL, 3.1), kind="drawing",
        alt="Two rooms side by side. The small left one is for single atoms O, the large right one for ozone. Between them a wide door with a crowd: an atom goes to ozone after 0.03 seconds, an ozone molecule goes back after 78 minutes. A narrow door leads into the room of the atoms: 8700 years for an O2. A narrow door leads out of the room of ozone, back to O2: 290 days.")
def doors(c):
    page(c, FULL, 3.1)
    y0, y1 = 1.9, 5.9
    room(c, 2.5, y0, 5.3, y1, tint(LIGHT, 0.9), None)
    room(c, 6.7, y0, 11.1, y1, tint(STUFF, 0.9), None)
    room(c, 5.3, 2.7, 6.7, 5.1, tint(GREY, 0.88), None)
    for a, b in (((2.5, y1), (5.3, y1)), ((5.3, y1), (5.3, 5.1)), ((5.3, 5.1), (6.7, 5.1)), ((6.7, 5.1), (6.7, y1)), ((6.7, y1), (11.1, y1)),
                 ((2.5, y0), (5.3, y0)), ((5.3, y0), (5.3, 2.7)), ((5.3, 2.7), (6.7, 2.7)), ((6.7, 2.7), (6.7, y0)), ((6.7, y0), (11.1, y0)),
                 ((2.5, y0), (2.5, 3.7)), ((2.5, 4.1), (2.5, y1)), ((11.1, y0), (11.1, 3.7)), ((11.1, 4.1), (11.1, y1))):
        c.segment(a, b, color=INK, width=2.0)
    hollow_way(c, (4.75, 4.45), (7.3, 4.45), INK, 2.4)
    hollow_way(c, (7.3, 3.35), (4.75, 3.35), LIGHT, 2.4)
    words(c, 6.0, 4.83, "0.03 s", INK, size=FINE)
    words(c, 6.0, 2.97, "78 minutes", LIGHT, size=FINE)
    for x, y in ((3.2, 5.2), (3.6, 2.6)):
        ball(c, x, y, "O", 0.24)
    for k, (x, y) in enumerate(((8.0, 5.25), (9.4, 5.2), (10.45, 4.75), (8.9, 4.2), (8.2, 2.55), (9.5, 3.1), (10.4, 2.5))):
        ball(c, x, y, "O3", 0.22, turn=53 * k)
    words(c, 3.9, y1 + 0.35, r"single atoms, $\mathrm{O}$", LIGHT)
    words(c, 8.9, y1 + 0.35, r"ozone, $\mathrm{O_3}$", STUFF)
    c.arrow((1.6, 3.9), (3.1, 3.9), color=LIGHT, width=1.2)
    c.arrow((10.6, 3.9), (12.0, 3.9), color=STUFF, width=1.2)
    ball(c, 0.95, 3.9, "O2", 0.24, turn=90)
    ball(c, 12.6, 4.2, "O2", 0.24, turn=10)
    ball(c, 12.6, 3.55, "O2", 0.24, turn=-15)
    words(c, 1.25, 2.95, "8700 years", LIGHT, size=FINE)
    words(c, 12.45, 2.8, "290 days", STUFF, size=FINE)
    words(c, 1.25, 1.35, "making", INK)
    words(c, 1.25, 0.9, "a narrow door", GREY, size=FINE)
    words(c, 6.0, 1.35, "building and splitting")
    words(c, 6.0, 0.9, "a wide door", GREY, size=FINE)
    words(c, 12.2, 1.35, "end")
    words(c, 12.2, 0.9, "a narrow door", GREY, size=FINE)


def ring(c, x, y, r, helper, oxide, first=("O3", "O2"), second=("O", "O2"), size=0.24, colour=HELPER, names=True, closed=True):
    """A helper on its round, clockwise: at the left the helper, at the right its oxide. first and second are what comes in and what goes
    out on the upper and on the lower way."""
    half_ring(c, x, y, r, 152, 30, colour)
    if closed:
        half_ring(c, x, y, r, -28, -150, colour)
    ball(c, x - r, y, helper, size)
    ball(c, x + r, y, oxide, size)
    if names:
        words(c, x - r + 1.75 * size, y, TEX[helper], pos="right")
        words(c, x + r - (2.7 if oxide == "HO2" else 2.2) * size, y, TEX[oxide], pos="left")
    d, h, far = 0.62 * r + 0.35, r + 0.85, 2.4 * size + 0.15
    for s, (into, out) in ((1, first), (-1, second)):
        if into is None:
            continue
        a, b = (x - s * d, y + s * h), (x + s * d, y + s * h)
        c.path([(x - s * d * 0.74 * t, y + s * (r + 0.08 + (h - r - 0.4) * t**2)) for t in np.linspace(0, 1, 12)], color=INK, width=1.2)
        end = (x + s * d * 0.74, y + s * (h - 0.32))
        pts = [(x + s * d * 0.74 * t, y + s * (r + 0.08 + (h - r - 0.40) * t**2)) for t in np.linspace(0, 1, 12)]
        c.path(pts[:-1], color=INK, width=1.2)
        c.arrow(pts[-3], end, color=INK, width=1.2)
        ball(c, *a, into, size)
        ball(c, *b, out, size)
        if names:
            words(c, a[0] - s * far, a[1], f"{ {'O3': 'O$_3$', 'O': 'O'}[into] }", pos="left" if s > 0 else "right", size=FINE)
            words(c, b[0] + s * far, b[1], "O$_2$", pos="right" if s > 0 else "left", size=FINE)


@figure("e2-04-one-chlorine", size=(FULL, 3.3), kind="mechanism",
        alt="A ring with an arrow that goes round clockwise. Left on the ring stands a chlorine atom, right ClO. On the upper way an ozone molecule comes in and an O2 goes out. On the lower way a single oxygen atom comes in and an O2 goes out. In the middle stands: free again, and ready.")
def one(c):
    page(c, FULL, 3.3)
    x, y = 6.73, 4.15
    ring(c, x, y, 2.05, "Cl", "ClO", size=0.34)
    words(c, x, y - 0.7, "free again,", HELPER)
    words(c, x, y - 1.15, "and ready", HELPER)
    for s, said, more in ((1, "first step", "ozone loses an atom"), (-1, "second step", "an atom takes it away")):
        words(c, 0.3 if s > 0 else 13.1, y + s * 2.45 + 0.23, said, pos="right" if s > 0 else "left")
        words(c, 0.3 if s > 0 else 13.1, y + s * 2.45 - 0.23, more, GREY, pos="right" if s > 0 else "left", size=FINE)


@figure("e2-04-cross-out", size=(FULL, 3.0), kind="drawing",
        alt="Three columns for three helpers: Cl, NO and OH. In each stand two steps under each other. The helper and its oxide are struck out on both sides. Under a line stands the same sum three times: ozone and one oxygen atom give two O2.")
def cross(c):
    page(c, FULL, 3.0)
    for k, (name, x, xo) in enumerate((("chlorine", "Cl", "ClO"), ("nitrogen monoxide", "NO", "NO_2"), ("hydroxyl", "OH", "HO_2"))):
        x0 = 0.1 + 4.5 * k
        card(c, x0, 0.3, x0 + 4.25, 7.2)
        words(c, x0 + 2.12, 6.65, name, HELPER)
        cols = (x0 + 0.62, x0 + 1.14, x0 + 1.6, x0 + 2.12, x0 + 2.72, x0 + 3.24, x0 + 3.72)
        for y, row, struck in ((5.4, (x, "+", r"O_3", "", xo, "+", r"O_2"), (0, 4)), (4.2, (xo, "+", "O", "", x, "+", r"O_2"), (0, 4))):
            for i, (u, said) in enumerate(zip(cols, row, strict=True)):
                if said:
                    words(c, u, y, "+" if said == "+" else rf"$\mathrm{{{said}}}$", GREY if i in struck else INK)
            c.arrow((x0 + 1.93, y), (x0 + 2.33, y), color=INK, width=1.0)
            for i in struck:
                c.segment((cols[i] - 0.34, y - 0.2), (cols[i] + 0.34, y + 0.22), color=STUFF, width=1.5)
        c.segment((x0 + 0.3, 3.4), (x0 + 3.95, 3.4), color=INK, width=1.0)
        words(c, x0 + 2.12, 2.65, r"$\mathrm{O_3 + O \rightarrow 2\,O_2}$", STUFF)
        for u, sp in ((0.7, "O3"), (1.5, "O"), (2.75, "O2"), (3.55, "O2")):
            ball(c, x0 + u, 1.25, sp, 0.21)
        c.arrow((x0 + 1.86, 1.25), (x0 + 2.3, 1.25), color=INK, width=1.0)


GREEN = "#3B7D53"                          # the letters of chlorine in the structures


@figure("e2-04-where-the-chlorine-sleeps", size=(FULL, 2.3), kind="structure",
        alt="Left, on a dark ground, two molecules in which chlorine sleeps, with all electrons in pairs: hydrogen chloride and chlorine nitrate. Right, on a pale ground, the two awake forms: a chlorine atom with one electron alone, and chlorine monoxide with one electron alone.")
def sleeps(c):
    page(c, FULL, 2.3)
    room(c, 0.1, 0.3, 7.9, 5.05, tint("#475569", 0.84), None)
    room(c, 8.3, 0.3, 13.35, 5.05, tint("#FCD34D", 0.72), None)
    words(c, 4.0, 5.45, r"\textbf{asleep}")
    words(c, 10.8, 5.45, r"\textbf{awake}", HELPER)
    molecules.lewis(c, molecules.structure("structures/hydrogen-chloride.yaml"), at=(1.2, 2.9), bond=1.0)
    words(c, 1.6, 0.95, "HCl")
    molecules.lewis(c, molecules.structure("structures/chlorine-nitrate.yaml"), at=(3.7, 3.0), bond=1.0)
    words(c, 5.4, 0.95, "ClONO$_2$")
    for x, said in ((9.4, "Cl"), (11.95, "ClO")):
        words(c, x, 0.95, rf"{said}$^{{\bullet}}$", HELPER)
    d, x, y = 0.3, 9.4, 2.9
    words(c, x, y, "Cl", GREEN)
    for u, v in ((-0.07, d), (0.07, d), (-0.07, -d), (0.07, -d), (-d - 0.05, 0.07), (-d - 0.05, -0.07)):
        c.point((x + u, y + v), color=GREEN, r=0.95)
    c.point((x + d + 0.05, y), color=GREEN, r=0.95)
    molecules.lewis(c, molecules.structure("structures/chlorine-monoxide.yaml"), at=(11.45, 2.9), bond=1.0)


@figure("e2-04-check-catalyst", size=(FULL, 2.9), kind="mechanism",
        alt="Three drawings of rounds. In the first OH takes an atom from ozone and becomes HO2, and gives it to a single oxygen atom, and is OH again. In the second Cl takes an atom from ozone and becomes ClO, but then NO2 comes in, and ClONO2 stands at the end; no arrow leads back to Cl. In the third Br becomes BrO and is Br again.")
def three(c):
    page(c, FULL, 2.9)
    y = 3.35
    for k, (x, helper, oxide) in enumerate(((2.25, "OH", "HO2"), (6.73, "Cl", "ClO"), (11.2, "Br", "BrO"))):
        words(c, x, 6.95, rf"\textbf{{{('first', 'second', 'third')[k]}}}")
        if k == 1:
            ring(c, x, y, 1.2, helper, oxide, second=(None, None), closed=False, size=0.21)
            half_ring(c, x, y, 1.2, -28, -78, HELPER)
            ball(c, x + 1.15, y - 2.05, "NO2", 0.21)
            words(c, x + 1.15, y - 2.6, "NO$_2$", size=FINE)
            c.arrow((x + 1.0, y - 1.75), (x + 0.68, y - 1.15), color=INK, width=1.2)
            ball(c, x - 0.5, y - 1.45, "ClONO2", 0.21, name=True, down=0.62)
        else:
            ring(c, x, y, 1.2, helper, oxide, size=0.21)


@figure("e2-04-problem-no-cycle", size=(FULL, 2.4), kind="mechanism",
        alt="Two steps as ball models with the letters of the atoms, without formulas. First step: N with one O meets three O in a bent row; after the arrow stand N with two O, and two O together. Second step: N with two O meets a single O; after the arrow stand N with one O, and two O together.")
def nitrogen(c):
    page(c, FULL, 2.4)
    for y, name, row in ((4.55, "first step", ("NO", "O3", "NO2", "O2")), (1.5, "second step", ("NO2", "O", "NO", "O2"))):
        card(c, 0.15, y - 1.3, 13.3, y + 1.3, width=0.6)
        words(c, 0.45, y, name, pos="right")
        for x, sp in zip((3.8, 6.4, 9.75, 12.1), row, strict=True):
            ch.molecule(c, (x, y), sp, r=0.36, show="symbol")
        plus(c, 5.05, y)
        plus(c, 11.0, y)
        c.arrow((7.5, y), (8.5, y), color=INK, width=1.6)


@figure("e2-04-cfc-11-model", size=(FULL, 2.8), kind="molecule-3d",
        alt="Left a ball and stick model of CFC-11: a dark carbon atom with three green chlorine atoms and one fluorine atom, and no hydrogen. Right a ladder of heights with the time that a molecule lasts in the light: 4 days at 40 km, 11 days at 30 km, ten months at 20 km, 18 years at 15 km.")
def cfc(c):
    page(c, FULL, 2.8)
    models.molecule(c, molecules.structure("structures/trichlorofluoromethane.yaml"), turn=-20, tilt=18, scale=1.05, at=(3.2, 4.1))
    words(c, 3.2, 1.05, r"CFC-11, $\mathrm{CCl_3F}$")
    words(c, 3.2, 0.55, "no hydrogen in it", GREY, size=FINE)
    y = lambda z: 0.75 + (z - 12) * 0.185
    x0 = 8.1
    c.segment((x0, y(12)), (x0, y(43.5)), color=INK, width=0.9)
    words(c, x0 - 0.1, y(43.5) + 0.3, "height, km", pos="center")
    for z, said in ((40, "4 days"), (30, "11 days"), (20, "ten months"), (15, "18 years")):
        c.segment((x0 - 0.1, y(z)), (x0, y(z)), color=INK, width=0.8)
        words(c, x0 - 0.2, y(z), f"{z}", pos="left", size=FINE, tick=True)
        long = {40: 4, 30: 11, 20: 305, 15: 6570}[z]
        w = 0.4 + 0.72 * math.log10(long)
        room(c, x0 + 0.05, y(z) - 0.24, x0 + w, y(z) + 0.24, mix(LIGHT, 0.6), LIGHT, 0.8)
        words(c, x0 + w + 0.15, y(z), said, pos="right")
    sun(c, 12.6, 6.4, 0.3)


SNOW = "#DBEAFE"


def grain(c, x, y, r, seed=1):
    """A grain of ice with six blunt corners."""
    pts = []
    for k in range(6):
        for d in (-13, 13):
            a = math.radians(60 * k + d + 7 * seed)
            pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    c.polygon(pts, fill=SNOW, color=WATER, width=1.3, layer=FILL)


@figure("e2-04-on-the-ice", size=(FULL, 2.9), kind="mechanism",
        alt="Three pictures of a grain of ice in the dark. First an HCl sits on the grain and a chlorine nitrate comes down. Then Cl2 leaves, and nitric acid stays on the grain. Last a large grain sinks with several molecules of nitric acid.")
def ice(c):
    page(c, FULL, 2.9)
    room(c, 0.05, 1.45, 13.4, 7.3, "#E2E8F0", None)
    grain(c, 2.3, 3.1, 1.25, 1)
    ball(c, 1.75, 4.42, "HCl", 0.25, turn=80)
    words(c, 1.35, 4.95, "HCl", pos="left")
    ball(c, 3.2, 5.95, "ClONO2", 0.25, turn=-20)
    words(c, 3.2, 6.85, "ClONO$_2$")
    c.arrow((3.0, 5.2), (2.6, 4.45), color=INK, width=1.2)
    c.arrow((4.0, 3.1), (4.9, 3.1), color=INK, width=1.8)
    grain(c, 6.7, 3.1, 1.25, 1)
    ball(c, 6.3, 4.55, "HNO3", 0.25)
    words(c, 5.9, 5.5, "HNO$_3$ stays", size=FINE)
    ball(c, 8.0, 5.7, "Cl2", 0.27, turn=40)
    words(c, 8.0, 6.45, "Cl$_2$ leaves", HELPER)
    c.arrow((7.35, 4.5), (7.75, 5.2), color=HELPER, width=1.6)
    grain(c, 11.2, 3.9, 1.6, 2)
    for u, v, t in ((-0.75, 0.5, 20), (0.65, 0.75, 200), (0.1, -0.55, 90)):
        ball(c, 11.2 + u, 3.9 + v, "HNO3", 0.2, turn=t)
    hollow_way(c, (13.05, 3.4), (13.05, 1.75), WATER, 1.8)
    words(c, 11.2, 6.1, "a large grain sinks", WATER)
    for x, said in ((2.3, "two sleepers meet"), (6.7, "one is awake, one stays"), (11.2, "and takes the acid down")):
        words(c, x, 0.85, said)


@figure("e2-04-three-views-the-hole", size=(FULL, 2.9), kind="three-views",
        alt="Three panels. What you see: a map from above with a large blue patch over the white continent at the pole. What the particles do: a grain of ice lets Cl2 go, the sun splits it, and chlorine and ClO go round with ozone. What we write: two O3 give three O2.")
def views(c):
    page(c, FULL, 2.9)
    for x0, said in ((0.1, "What a satellite sees"), (4.6, "What the particles do"), (9.1, "What we write")):
        words(c, x0 + 2.13, 7.0, rf"\textbf{{{said}}}")
        card(c, x0, 0.3, x0 + 4.25, 6.6)
    x, y = 2.23, 3.7
    for r, fill in ((1.85, "#7DBB57"), (1.5, "#3FB6A8"), (1.22, "#2563EB"), (0.98, "#6D28D9")):
        c.circle((x, y), r, fill=mix(fill, 0.25), color=None, layer=FILL)
    c.circle((x, y), 1.85, color=INK, width=1.1)
    land = [(0.85 + 0.1 * math.sin(3 * a) + 0.07 * math.sin(5 * a + 1), a) for a in np.linspace(0, 2 * math.pi, 50)]
    c.path([(x + r * math.cos(a), y + r * math.sin(a)) for r, a in land], color="white", width=1.6)
    words(c, x, 1.25, "little ozone", "#5B21B6")
    words(c, x, 0.8, "over the pole", "#5B21B6")
    sun(c, 5.25, 5.95, 0.24)
    grain(c, 5.6, 4.15, 0.55, 1)
    ball(c, 7.0, 5.3, "Cl2", 0.2, turn=20)
    c.arrow((6.1, 4.65), (6.6, 5.0), color=HELPER, width=1.2)
    photon(c, (5.65, 5.95), (6.65, 5.55), width=1.1, waves=2, high=0.07)
    half_ring(c, 7.1, 2.25, 0.8, 150, 35, HELPER)
    half_ring(c, 7.1, 2.25, 0.8, -30, -145, HELPER)
    c.arrow((7.05, 4.9), (6.65, 3.2), color=HELPER, width=1.2)
    ball(c, 6.3, 2.25, "Cl", 0.2)
    ball(c, 7.9, 2.25, "ClO", 0.2, turn=60)
    ball(c, 7.6, 3.85, "O3", 0.2, turn=10)
    c.arrow((7.45, 3.55), (7.2, 3.15), color=INK, width=1.0)
    c.arrow((7.75, 3.0), (8.15, 3.35), color=INK, width=1.0)
    ball(c, 8.35, 3.6, "O2", 0.2, turn=60)
    ball(c, 6.0, 0.95, "O2", 0.2)
    c.arrow((6.7, 1.4), (6.35, 1.1), color=INK, width=1.0)
    words(c, 11.23, 4.6, r"$\mathrm{2\,O_3 \rightarrow 3\,O_2}$", STUFF)
    words(c, 11.23, 3.2, "no single atom O,", GREY, size=FINE)
    words(c, 11.23, 2.78, "no hard light", GREY, size=FINE)
    words(c, 11.23, 1.5, "2 to 3 percent", AIR)
    words(c, 11.23, 1.0, "less ozone each day", AIR)
