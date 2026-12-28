"""Q2, Chapter 3, fig:bas-three-views. Water as you see it, as molecules, and as a sum of functions."""
from _q2_03 import FULL, HYBRID, INK, STRUT, card, figure, lines, lobes, math, molecule, np, page, structure, tint


@figure("q2-03-three-views-water", size=(FULL, 2.35), kind="three-views",
        alt="Three panels. What you see: a drop of water that hangs from a tap. What the particles do: seven water molecules in all directions. What the symbols say: the three nuclei of one molecule with small "
            "clouds of functions on them, and under it psi equals c1 chi 1 plus c2 chi 2 and so on to cK chi K.")
def views(c):
    page(c, FULL, 2.35)
    for k, w in enumerate(("what you see", "what the particles do", "what the symbols say")):
        card(c, 0.05 + 4.5 * k, 0.75, 4.35 + 4.5 * k, 5.9)
        c.text((2.2 + 4.5 * k, 0.3), STRUT + w, color="muted")
    c.polygon([(1.65, 5.9), (2.75, 5.9), (2.75, 5.0), (2.6, 4.85), (1.8, 4.85), (1.65, 5.0)], color="muted", fill=tint(INK, 0.75), width=1.0)
    t = np.linspace(0, 2 * math.pi, 121)
    c.polygon(np.stack([2.2 + 0.95 * np.sin(t) * np.sin(t / 2) ** 1.6, 2.75 + 1.25 * np.cos(t)], axis=1), color=HYBRID, fill=tint(HYBRID, 0.8), width=1.2)
    c.curve([(2.2 - 0.62 * math.sin(a), 2.55 - 0.62 * math.cos(a)) for a in np.linspace(0.35, 1.25, 20)], color="white", width=2.0)
    m = structure("structures/water.yaml")
    for x, y, turn, tilt in ((5.45, 5.05, 0, 10), (7.1, 5.1, 70, 40), (8.1, 3.85, 200, 20), (6.6, 3.55, 130, -20), (5.25, 2.75, 40, 60), (7.7, 1.95, 300, 15), (6.1, 1.6, 250, 50)):
        molecule(c, m, turn=turn, tilt=tilt, scale=0.5, at=(x, y))
    o, h1, h2 = (11.2, 4.35), (9.95, 3.35), (12.45, 3.35)
    for h in (h1, h2):
        c.segment(o, h, color="muted", width=1.0)
        lobes(c, *h, "s", 0.55)
        lobes(c, h[0], h[1], "p", 0.3)
    lobes(c, *o, "p", 0.95)
    lobes(c, *o, "s", 0.55)
    for p, w in ((o, "O"), (h1, "H"), (h2, "H")):
        c.text(p, STRUT + w)
    lines(c, 11.2, 2.0, r"$\psi = c_1\chi_1 + c_2\chi_2$", r"$+ \dots + c_K\chi_K$", step=0.6)
