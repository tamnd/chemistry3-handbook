"""E2, Chapter 8: the oxygen demand. The sugar, the bottle in the dark, what it leaves out, and three bottles."""

from _e2_08 import (
    CARBON,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    Plot,
    bottle,
    card,
    ch,
    dotted,
    figure,
    microbe,
    np,
    page,
    tint,
    words,
)



def slow(t, demand=20.0, kd=0.23):
    """The oxygen that the microbes have used after t days, in mg/L."""
    return demand * (1 - np.exp(-kd * np.asarray(t, float)))


@figure("e2-08-sugar-and-oxygen", size=(FULL, 2.9), kind="particles",
        alt="An account of atoms. At the left one molecule of glucose, written as its formula, and six molecules of oxygen. An arrow with microbes on it. At the right six molecules of carbon dioxide and six of water. Below, the same numbers on both sides: 6 carbon, 12 hydrogen and 18 oxygen atoms.")
def sugar(c):
    page(c, FULL, 2.9)
    card(c, 0.2, 2.3, 5.4, 7.1)
    card(c, 8.05, 2.3, 13.25, 7.1)
    c.rounded_rect(0.45, 3.9, 2.55, 5.5, 0.14, color=SOIL, width=1.3, fill=tint(SOIL, 0.88))
    words(c, 1.5, 5.0, "glucose", SOIL)
    words(c, 1.5, 4.4, r"$\mathrm{C_6H_{12}O_6}$")
    words(c, 2.95, 4.7, "+")
    for k in range(6):
        ch.molecule(c, (3.75 + 0.95 * (k % 2), 6.2 - 1.45 * (k // 2)), "O2", r=0.26, turn=20 + 50 * k, show="none")
    for k in range(6):
        ch.molecule(c, (8.85 + 1.2 * (k % 2), 6.2 - 1.45 * (k // 2)), "CO2", r=0.22, turn=(10, -20, 30, 0, -35, 15)[k], show="none")
        ch.molecule(c, (11.65 + 1.0 * (k % 2), 6.2 - 1.45 * (k // 2)), "H2O", r=0.24, turn=60 * k, show="none")
    c.arrow((5.6, 4.7), (7.85, 4.7), color=INK, width=2.0)
    for x, y, a in ((6.1, 5.4, 20), (6.75, 5.85, -30), (7.2, 5.3, 60)):
        microbe(c, x, y, 0.17, a)
    words(c, 6.7, 4.2, "microbes", size=FINE)
    words(c, 4.2, 2.65, r"6 $\mathrm{O_2}$", STUFF)
    words(c, 1.5, 2.65, "1 glucose", SOIL)
    words(c, 9.45, 2.65, r"6 $\mathrm{CO_2}$")
    words(c, 12.1, 2.65, r"6 $\mathrm{H_2O}$")
    for y, name, one, two in ((1.75, "carbon, C", "6", "6"), (1.2, "hydrogen, H", "12", "12"), (0.65, "oxygen, O", "6 + 12 = 18", "12 + 6 = 18")):
        words(c, 6.72, y, name, GREY)
        words(c, 2.8, y, one)
        words(c, 10.65, y, two)


@figure("e2-08-bottle-in-the-dark", size=(FULL, 3.0), kind="graph",
        alt="Oxygen used in a closed bottle, from 0 to 30 milligrams in a litre, against the time from 0 to 20 days. A full line rises fast, reaches 13.7 at five days and bends toward a dashed level at 20. After about eight days a broken line leaves it upward and reaches 28 at the end: the ammonia.")
def closed(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.5, 1.25, 12.9, 6.9), (0, 20), (0, 30))
    p.axes(range(0, 21, 5), range(0, 31, 5), "days in the dark", "oxygen used, mg/L")
    dotted(p, 20, "all that the waste will take", 0.3, GREY)
    t = np.linspace(0, 20, 300)
    late = slow(t) + 9.0 / (1 + np.exp(-0.75 * (t - 12.5)))
    p.points(t[t >= 7], late[t >= 7], LIFE, 1.6, "dashed")
    p.points(t, slow(t), COMPUTED, 2.0)
    five = float(slow(5))
    assert round(five, 1) == 13.7
    p.upright(5, 0, five, STUFF)
    p.level(five, 0, 5, STUFF)
    p.dots([5], [five], 2.6, STUFF)
    p.text(5.4, 12.2, r"$\mathrm{BOD_5} = 13.7$", STUFF, pos="right")
    p.text(5.4, 10.1, "after five days: 68 percent", STUFF, pos="right", size=FINE)
    p.text(12.0, 26.6, "with the ammonia,", LIFE, pos="left", size=FINE)
    p.text(12.0, 24.7, "which begins later", LIFE, pos="left", size=FINE)
    p.text(19.6, 16.9, "food for microbes only", COMPUTED, pos="left", size=FINE)


@figure("e2-08-what-bod5-leaves-out", size=(FULL, 2.8), kind="drawing",
        alt="Three closed bottles. In the first lie a piece of wood and two leaves with a few microbes beside them. In the second float molecules of ammonia, and there is one microbe. In the third small black dots float among microbes that are struck out.")
def leaves_out(c):
    page(c, FULL, 2.8)
    said = (("too slow", "wood and leaves"), ("too few at the start", "ammonia"), ("nobody left to eat", "a poison for microbes"))
    for k, (one, two) in enumerate(said):
        x = 2.25 + 4.48 * k
        bottle(c, x, 1.55, 3.1, 3.4, 1.0)
        words(c, x, 0.95, rf"\textbf{{{one}}}")
        words(c, x, 0.4, two, GREY)
    c.polygon([(1.15, 1.75), (3.0, 1.95), (3.05, 2.3), (1.2, 2.1)], fill="#C08552", color=SOIL, width=1.0)
    for y in (0.0, 0.1):
        c.segment((1.35, 1.88 + y), (2.85, 2.03 + y), color=SOIL, width=0.6)
    leaf(c, 1.3, 2.75, 1.1, 25)
    leaf(c, 2.35, 3.5, 1.0, -20)
    for x, y, a in ((1.4, 4.1, 30), (2.8, 2.75, 100), (2.1, 4.3, -20)):
        microbe(c, x, y, 0.16, a)
    for x, y, a in ((5.7, 2.2, 0), (7.4, 2.5, 70), (6.3, 3.1, 140), (7.6, 3.9, 200), (5.8, 4.2, 40)):
        ch.molecule(c, (x, y), "NH3", r=0.23, turn=a, show="none")
    microbe(c, 6.8, 3.75, 0.16, 25)
    words(c, 6.75, 4.45, "?", GREY)
    for x, y, a in ((10.3, 2.2, 10), (11.9, 2.6, 80), (10.8, 3.4, 150), (12.0, 4.0, 30), (10.2, 4.3, -40)):
        microbe(c, x, y, 0.18, a, dead=True)
    for x, y in ((10.9, 2.65), (11.4, 2.0), (12.2, 3.3), (11.35, 3.1), (10.1, 3.2), (11.2, 4.4), (10.7, 1.85)):
        c.point((x, y), color=CARBON, r=1.7)


def leaf(c, x, y, long, deg, color=SOIL):
    a = np.radians(deg)
    at = lambda u, v: (x + long * (u * np.cos(a) - v * np.sin(a)), y + long * (u * np.sin(a) + v * np.cos(a)))
    half = [(t / 14, 0.24 * np.sin(np.pi * t / 14) ** 0.9) for t in range(15)]
    c.polygon([at(u, v) for u, v in half] + [at(u, -v) for u, v in reversed(half)], color=color, fill="#D9B27C", width=1.0)
    c.segment(at(0, 0), at(0.85, 0), color=color, width=0.7)


@figure("e2-08-check-demand", size=(FULL, 2.6), kind="graph",
        alt="Three small graphs on squared paper, one for each bottle: oxygen from 0 to 10 milligrams in a litre against 12 days. Bottle 1 falls from 9 to 3 at five days and to about 1.5 at the end. Bottle 2 stays near 9. Bottle 3 falls from 9 to 7 at five days, lies flat until day 7 and then falls again to about 3.")
def three(c):
    page(c, FULL, 2.6)
    t = np.linspace(0, 12, 240)
    fall = lambda drop, k: 9 - drop * (1 - np.exp(-k * t)) / (1 - np.exp(-5 * k))
    third = fall(2.0, 0.7) - np.where(t > 7, 4.6 * (1 - np.exp(-0.09 * np.clip(t - 7, 0, None) ** 1.7)), 0)
    for k, o in enumerate((fall(6.0, 0.3), fall(0.2, 0.3), third)):
        x0 = 1.15 + 4.25 * k
        p = Plot(c, (x0, 1.25, x0 + 3.75, 5.5), (0, 12), (0, 10))
        for x in range(0, 13):
            p.upright(x, color=tint(GREY, 0.7 if x == 5 else 0.82), width=0.8 if x == 5 else 0.4, dash="solid")
        for y in range(0, 11):
            p.level(y, color=tint(GREY, 0.82), width=0.4, dash="solid")
        p.axes((0, 5, 10), (0, 3, 6, 9) if k == 0 else (), "", "oxygen, mg/L" if k == 0 else "")
        p.points(t, o, GREY, 2.0)
        p.text(10.3, 8.9 if k != 1 else 6.5, rf"\textbf{{{k + 1}}}", halo=True)
    words(c, 7.3, 0.4, "days in the dark")


