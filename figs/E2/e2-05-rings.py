"""E2, Chapter 5: the reactions as pictures: a drop of fog, the light that splits nitrogen dioxide, the ring, and gases that become dust."""

from _e2_05 import (
    BLUE,
    DUST,
    FINE,
    FULL,
    GREY,
    HAZE,
    INK,
    LIFE,
    NO,
    NO2,
    O3,
    SOIL,
    STUFF,
    TEX,
    VIOLET,
    WATER,
    ball,
    card,
    ch,
    fade,
    figure,
    half_ring,
    math,
    mix,
    np,
    page,
    pass_by,
    photon,
    plus,
    tint,
    tower,
    words,
)

COLOURS = "real"


def soot(c, x, y, r=0.16, seed=3, n=9):
    """A grain of soot: small dark balls that hold together."""
    turn = np.random.default_rng(seed).uniform(0, 2 * math.pi, n)
    for k in range(n):
        s = r * 0.95 * math.sqrt(k)
        c.circle((x + s * math.cos(turn[k]), y + s * math.sin(turn[k])), r, fill="#374151", color="#111827", width=0.6)


@figure("e2-05-sulfur-on-a-drop", size=(FULL, 3.3), kind="mechanism",
        alt="Left a large drop of fog with a grain of soot in it. Two sulfur dioxide molecules and two nitrogen dioxide molecules go in from the air. In the drop they meet water, and hydrogen ions and sulfate ions, which are sulfuric acid, stay behind. Then an arrow: the water leaves. Right a much smaller drop: the grain of soot with a thin coat that is full of the same ions.")
def on_a_drop(c):
    page(c, FULL, 3.3)
    x, y, r = 5.0, 4.35, 2.75
    c.circle((x, y), r, n=90, fill=tint(BLUE, 0.55), color=WATER, width=1.6)
    for k, (sp, u, v) in enumerate((("SO2", 0.75, 6.6), ("SO2", 0.75, 4.7), ("NO2", 0.75, 2.35), ("NO2", 2.0, 0.95))):
        ball(c, u, v, sp, 0.27, turn=(20, -30, 10, 20)[k], name=True, down=0.66)
    for p, q in (((1.35, 6.45), (3.0, 5.75)), ((1.4, 4.7), (2.75, 4.6)), ((1.4, 2.55), (2.95, 3.35)), ((2.6, 1.25), (3.55, 2.2))):
        c.arrow(p, q, color=INK, width=1.2)
    soot(c, 4.45, 4.55)
    for u, v, a in ((4.2, 6.3, 20), (5.5, 6.45, -40), (3.5, 4.0, 80), (5.0, 2.35, 200), (4.3, 3.0, -70), (6.4, 5.95, 100), (5.2, 3.3, 10), (7.15, 5.7, 160)):
        ball(c, u, v, "H2O", 0.2, turn=a)
    for u, v in ((5.95, 5.1), (6.45, 3.75)):
        ball(c, u, v, "SO4^2-", 0.24, turn=20)
    for u, v in ((5.3, 5.55), (6.95, 4.95), (5.65, 4.1), (6.1, 2.8)):
        ball(c, u, v, "H+", 0.24)
    words(c, x, 7.6, "a drop of fog", WATER)
    words(c, x, 1.0, r"$\mathrm{SO_4^{2-}}$ and $\mathrm{H^+}$: sulfuric acid", STUFF)
    c.arrow((8.15, 4.35), (10.45, 4.35), color=WATER, width=1.8)
    words(c, 9.3, 4.75, "the water leaves", WATER, size=FINE)
    for k, (u, v) in enumerate(((8.7, 5.55), (9.4, 6.15), (10.0, 5.6))):
        ball(c, u, v, "H2O", 0.2, turn=70 * k)
        c.arrow((u, v + 0.3), (u + 0.1, v + 0.95), color=WATER, width=0.9)
    a = 11.95
    c.circle((a, 4.35), 1.2, n=60, fill=tint(STUFF, 0.86), color=STUFF, width=1.4)
    soot(c, a, 4.35)
    for deg in (100, 280):
        ball(c, a + 0.83 * math.cos(math.radians(deg)), 4.35 + 0.83 * math.sin(math.radians(deg)), "SO4^2-", 0.2, turn=deg)
    for deg in (20, 170, 215, 330):
        ball(c, a + 0.88 * math.cos(math.radians(deg)), 4.35 + 0.88 * math.sin(math.radians(deg)), "H+", 0.22)
    words(c, a, 2.75, "the acid stays,", STUFF)
    words(c, a, 2.3, "strong, on soot", STUFF)


@figure("e2-05-no2-breaks", size=(FULL, 2.7), kind="mechanism",
        alt="Two rows of models. Above, a violet photon meets a nitrogen dioxide molecule; after the arrow stand NO and a single oxygen atom. Below, this atom meets an O2, with a grey ball M beside them; after the arrow stands ozone, and M flies away with the energy.")
def breaks(c):
    page(c, FULL, 2.7)
    up, low, r = 5.35, 2.0, 0.42
    card(c, 0.15, 3.75, 13.3, 6.7, width=0.6)
    card(c, 0.15, 0.2, 13.3, 3.45, width=0.6)
    photon(c, (0.7, up + 0.85), (3.0, up + 0.12), color=VIOLET, width=1.8, waves=5, high=0.13)
    words(c, 0.45, up - 0.35, "violet light,", VIOLET, pos="right")
    words(c, 0.45, up - 0.8, "391 nm or less", VIOLET, pos="right", size=FINE)
    ball(c, 4.1, up, "NO2", r, name=True, down=1.05, color=NO2)
    c.arrow((5.7, up), (7.4, up), color=INK, width=1.7)
    ball(c, 8.9, up, "NO", r, name=True, down=1.05, color=NO)
    plus(c, 10.2, up)
    ball(c, 11.4, up, "O", r, name=True, down=1.05)
    ball(c, 1.0, low, "O", r, name=True, down=1.05)
    plus(c, 2.05, low)
    ball(c, 3.3, low, "O2", r, turn=25, name=True, down=1.05)
    plus(c, 4.5, low)
    ball(c, 5.4, low, "M", 0.36)
    c.arrow((6.3, low), (8.0, low), color=INK, width=1.7)
    ball(c, 9.2, low, "O3", r, name=True, down=1.05, color=O3)
    plus(c, 10.62, low)
    ball(c, 11.55, low, "M", 0.36)
    c.arrow((12.1, low + 0.3), (12.95, low + 0.8), color=GREY, width=1.3)
    words(c, 11.75, low - 1.05, "takes the energy", GREY, size=FINE)
    c.path([(11.4, up - 1.35), (11.4, 3.6), (1.0, 3.6), (1.0, low + 0.85)], color=mix("#1F2328", 0.45), width=1.0, dash="dashed")
    c.arrow((1.0, low + 0.95), (1.0, low + 0.6), color=GREY, width=1.0)


def the_ring(c, x, y, r, lower=True, size=0.32):
    """Nitrogen dioxide at the left and NO at the right. Above, light takes an atom off and O2 becomes ozone; below, ozone gives it back."""
    half_ring(c, x, y, r, 148, 34, VIOLET, 2.6)
    ball(c, x - r, y, "NO2", size)
    ball(c, x + r, y, "NO", size)
    words(c, x - r - 1.0 * size - 0.6, y, r"\textbf{NO$_2$}", NO2, pos="left")
    words(c, x + r + 1.0 * size + 0.35, y, r"\textbf{NO}", NO, pos="right")
    d, h = 1.55, r + 0.9
    pass_by(c, (x - d + 0.42, y + h - 0.16), (x, y + r + 0.08), (x + d - 0.48, y + h - 0.16))
    ball(c, x - d, y + h, "O2", 0.8 * size)
    ball(c, x + d, y + h, "O3", 0.8 * size)
    words(c, x - d - 0.55, y + h, TEX["O2"], pos="left")
    words(c, x + d + 0.6, y + h, r"\textbf{O$_3$}", O3, pos="right")
    if lower:
        half_ring(c, x, y, r, -34, -148, INK, 2.6)
        pass_by(c, (x + d - 0.48, y - h + 0.16), (x, y - r - 0.08), (x - d + 0.42, y - h + 0.16))
        ball(c, x + d, y - h, "O3", 0.8 * size)
        ball(c, x - d, y - h, "O2", 0.8 * size)
        words(c, x + d + 0.6, y - h, r"\textbf{O$_3$}", O3, pos="right")
        words(c, x - d - 0.55, y - h, TEX["O2"], pos="left")


@figure("e2-05-closed-loop", size=(FULL, 3.1), kind="mechanism",
        alt="A ring that goes round clockwise. Left on it stands NO2, right NO. On the upper way light shines on the ring, an O2 comes in and an ozone molecule goes out. On the lower way an ozone molecule comes in and an O2 goes out. In the middle stands: nothing made, nothing lost.")
def closed(c):
    page(c, FULL, 3.1)
    x, y, r = 6.73, 3.95, 1.95
    the_ring(c, x, y, r)
    photon(c, (2.2, 7.3), (4.95, 5.5), color=VIOLET, width=1.8, waves=5, high=0.13)
    words(c, 2.0, 7.35, "light", VIOLET, pos="left")
    words(c, x, y + 0.45, "in the sum")
    words(c, x, y - 0.05, "nothing made,")
    words(c, x, y - 0.55, "nothing lost")
    words(c, 13.2, 5.75, "light takes an O", VIOLET, pos="left")
    words(c, 13.2, 5.3, "and gives it to O$_2$", GREY, pos="left", size=FINE)
    words(c, 13.2, 2.65, "ozone hands", INK, pos="left")
    words(c, 13.2, 2.2, "the O back to NO", GREY, pos="left", size=FINE)


@figure("e2-05-loop-with-fumes", size=(FULL, 3.4), kind="mechanism",
        alt="The same ring, NO2 left and NO right. Above, light makes ozone as before. The lower way over ozone is pale and struck out. A second, green way runs from NO back to NO2: an HO2 radical comes in and an OH goes out. Below, OH and fumes make the next HO2. At the upper right four ozone molecules pile up.")
def fumes(c):
    page(c, FULL, 3.4)
    x, y, r = 6.2, 5.0, 1.75
    the_ring(c, x, y, r, lower=False)
    photon(c, (1.9, 7.95), (4.5, 6.4), color=VIOLET, width=1.8, waves=5, high=0.13)
    words(c, 1.7, 8.0, "light", VIOLET, pos="left")
    pale = mix("#1F2328", 0.62)
    a = np.radians(np.linspace(-20, -160, 40))                 # the way over ozone, no longer needed
    c.path([(x + 1.1 * math.cos(t), y + 0.1 + 0.85 * math.sin(t)) for t in a], color=pale, width=1.6, dash="dashed")
    words(c, x, y + 0.12, "over ozone:", GREY, size=FINE)
    words(c, x, y - 0.3, "not needed", GREY, size=FINE)
    half_ring(c, x, y, r, -34, -148, LIFE, 2.6)
    d, h = 1.55, r + 0.9
    pass_by(c, (x + d - 0.45, y - h + 0.16), (x, y - r - 0.08), (x - d + 0.42, y - h + 0.16), color=LIFE)
    ball(c, x + d, y - h, "HO2", 0.26)
    ball(c, x - d, y - h, "OH", 0.26)
    words(c, x + d + 0.65, y - h, r"HO$_2$", LIFE, pos="right")
    words(c, x - d - 0.55, y - h, "OH", LIFE, pos="left")
    pass_by(c, (x - d, y - h - 0.42), (x, y - h - 1.0), (x + d, y - h - 0.42), color=LIFE)
    c.arrow((x, 0.42), (x, 1.22), color=SOIL, width=2.2)
    words(c, x - 0.25, 0.6, "fumes and O$_2$", SOIL, pos="left")
    words(c, x + 0.35, 0.6, "one step or a chain", GREY, pos="right", size=FINE)
    for k, (u, v) in enumerate(((10.3, 8.15), (11.85, 8.2), (11.1, 7.45), (12.65, 7.5))):
        ball(c, u, v, "O3", 0.25, turn=(10, -25, 30, -10)[k])
    words(c, 11.45, 6.75, "ozone piles up", O3)
    words(c, 13.2, 3.15, "a radical", LIFE, pos="left")
    words(c, 13.2, 2.7, "gives the O to NO", GREY, pos="left", size=FINE)


@figure("e2-05-three-views-brown-air", size=(FULL, 3.0), kind="drawing",
        alt="Three panels side by side. Seen: houses of a city under a haze with a brown edge, and blue sky above. There: many pairs of balls, nitrogen and oxygen, among them one NO2 molecule, and a violet photon that flies towards it. Written: the three equations of the ring, and under a line the one that opens it.")
def three(c):
    page(c, FULL, 3.0)
    y0, y1 = 0.25, 6.55
    for x0, x1, name in ((0.1, 4.2, "seen"), (4.5, 8.6, "there"), (8.9, 13.36, "written")):
        words(c, (x0 + x1) / 2, 7.1, rf"\textbf{{{name}}}")
        if name != "seen":
            card(c, x0, y0, x1, y1, width=0.8)
    fade(c, 0.1, 4.2, 4.3, y1, "#C9DCEB", "#8FB8DA")
    fade(c, 0.1, 4.2, y0, 3.2, "#E3D5B8", "#CDB182")
    fade(c, 0.1, 4.2, 3.2, 4.3, "#CDB182", "#C9DCEB", n=30)
    c.segment((0.1, 0.75), (4.2, 0.75), color=INK, width=0.8)
    c.polygon([(0.1, y0), (4.2, y0), (4.2, 0.75), (0.1, 0.75)], fill="#A8A29E", color=None)
    for u, w, h in ((0.55, 0.55, 1.2), (1.2, 0.5, 1.9), (1.8, 0.6, 1.45), (2.5, 0.55, 2.2), (3.1, 0.5, 1.3), (3.7, 0.6, 1.7)):
        tower(c, u, 0.75, w, h, fill=mix(HAZE, 0.45), lit="#EFE6D2")
    c.path([(0.1, y0), (4.2, y0), (4.2, y1), (0.1, y1)], closed=True, color=INK, width=0.9)
    rnd, places = np.random.default_rng(12), []
    here = (6.75, 2.75)
    while len(places) < 25:
        p = (rnd.uniform(4.85, 8.25), rnd.uniform(0.6, 6.2))
        clear = math.hypot(p[0] - here[0], p[1] - here[1]) > 0.9 and math.hypot(p[0] - here[0], p[1] - here[1] + 0.6) > 0.8 and all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.62 for q in places)
        t = np.clip(((p[0] - 5.0) * 1.35 + (p[1] - 5.9) * -2.65) / (1.35**2 + 2.65**2), 0, 1)
        if clear and math.hypot(p[0] - 5.0 - 1.35 * t, p[1] - 5.9 + 2.65 * t) > 0.45:
            places.append(p)
    for k, p in enumerate(places):
        ch.molecule(c, p, "O2" if k % 5 == 0 else "N2", r=0.17, turn=float(rnd.uniform(0, 360)), show="none")
    ball(c, *here, "NO2", 0.27, turn=15)
    words(c, here[0], here[1] - 0.62, r"\textbf{NO$_2$}", NO2)
    photon(c, (5.0, 5.9), (6.35, 3.25), color=VIOLET, width=1.7, waves=6, high=0.12)
    said = ((5.72, r"$\mathrm{NO_2 \rightarrow NO + O}$", INK), (4.95, r"$\mathrm{O + O_2 \rightarrow O_3}$", INK), (4.05, r"$\mathrm{NO + O_3 \rightarrow NO_2 + O_2}$", INK),
            (1.85, r"$\mathrm{HO_2 + NO \rightarrow OH + NO_2}$", LIFE))
    for y, text, colour in said:
        words(c, 11.13, y, text, colour)
    words(c, 11.13, 6.27, "light", VIOLET, size=FINE)
    words(c, 11.13, 3.4, "a ring that is closed", GREY, size=FINE)
    c.segment((9.2, 2.9), (13.06, 2.9), color=GREY, width=0.7)
    words(c, 11.13, 2.4, "and the one that opens it", GREY, size=FINE)
    words(c, 11.13, 1.1, "ozone is left over", O3)


@figure("e2-05-gases-become-dust", size=(FULL, 3.5), kind="mechanism",
        alt="Above, models: an ammonia molecule and a nitric acid molecule. A curved arrow carries the hydrogen from the acid to the ammonia. A double arrow leads to an ammonium ion and a nitrate ion. Below, a round grain in which many ammonium and nitrate ions sit side by side with a few water molecules. Around it single gas molecules move in and out.")
def dust(c):
    page(c, FULL, 3.5)
    y, r = 7.45, 0.4
    ball(c, 1.35, y, "NH3", r, name=True, down=1.1)
    plus(c, 2.65, y)
    ball(c, 4.3, y, "HNO3", r, name=True, down=1.1)
    c.arrow((6.1, y + 0.1), (7.6, y + 0.1), color=INK, width=1.5)
    c.arrow((7.6, y - 0.14), (6.1, y - 0.14), color=INK, width=1.5)
    words(c, 6.85, y + 0.5, "cold", WATER, size=FINE)
    words(c, 6.85, y - 0.55, "warm", STUFF, size=FINE)
    ball(c, 9.1, y, "NH4+", r, name=True, down=1.1)
    ball(c, 11.6, y, "NO3-", r, name=True, down=1.1)
    pass_by(c, (3.1, y + 0.62), (2.65, y + 1.05), (1.95, y + 0.55), color=STUFF)
    x, z, big = 6.73, 2.95, 2.55
    c.circle((x, z), big, n=90, fill=tint(BLUE, 0.78), color=DUST, width=1.4)
    s, k = 0.86, 0
    for j in range(-3, 4):
        for i in range(-3, 4):
            u, v = x + s * (i + 0.08 * (-1) ** j), z + s * j
            if math.hypot(u - x, v - z) > big - 0.45:
                continue
            k += 1
            if (i, j) in ((-1, 2), (2, 0), (1, -2), (-2, -1)):
                ball(c, u, v, "H2O", 0.2, turn=53 * k)
            else:
                ball(c, u, v, "NH4+" if (i + j) % 2 else "NO3-", 0.22, turn=31 * k)
    for u, v, sp, a in ((1.3, 4.3, "NH3", 20), (2.6, 2.5, "HNO3", 40), (1.0, 1.2, "HNO3", -30), (12.2, 4.3, "HNO3", 10), (10.9, 2.4, "NH3", 60), (12.4, 1.3, "NH3", 0)):
        ball(c, u, v, sp, 0.2, turn=a)
    c.arrow((3.1, 2.65), (4.0, 2.8), color=INK, width=1.1)
    c.arrow((1.75, 4.15), (4.15, 3.75), color=INK, width=1.1)
    c.arrow((9.4, 2.65), (10.4, 2.5), color=INK, width=1.1)
    words(c, 1.9, 5.2, "gas", GREY)
    words(c, 11.7, 5.2, "gas", GREY)
    words(c, 6.73, 0.13, "a grain of salt with some water", DUST)
