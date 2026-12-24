"""Q1, Chapter 14, fig:mis-three-views-rest. A flame, two electrons that keep apart, and the energy of N2 with the rest as a line at its top."""

from _q1_14 import BACK, FULL, INK, KINETIC, WALL, bar, cloud, electron, math, np, nucleus, page, text

from chb.figlib import figure

COLOURS = "real"
H = 2.55


@figure("q1-14-three-views-rest", size=(FULL, H), kind="three-views",
        alt="Three pictures side by side. A candle with a yellow flame. A round cloud with a nucleus and two electrons on opposite sides. A tall grey bar with a thin red line at its top, the rest.")
def views(c):
    page(c, FULL, H)
    # the flame of a candle
    x, y = 2.1, 1.35
    c.path([(x - 0.6, y), (x + 0.6, y), (x + 0.6, y + 1.55), (x - 0.6, y + 1.5)], closed=True, color=WALL, fill="#F3EBD8", width=0.9)
    c.segment((x, y + 1.52), (x, y + 1.95), color=INK, width=1.4)
    for w, h, col in ((0.62, 2.7, "#FDE68A"), (0.4, 1.9, "#FBBF24"), (0.24, 0.85, "#93A7D8")):
        u = np.linspace(0, 1, 60)
        half = w * 1.75 * np.sqrt(u) * (1 - u) ** 0.85
        side = [(x + a, y + 1.68 + h * b) for a, b in zip(half, u)]
        c.path(side + [(2 * x - a, b) for a, b in side[::-1]], closed=True, color=None, fill=col, layer=BACK)
    text(c, x, 0.55, "the flame", INK, size="small")
    # two electrons
    x, y = 6.6, 3.45
    cloud(c, x, y, 1.95)
    nucleus(c, x, y, 0.24, words="2+")
    for s in (-1, 1):
        electron(c, x + 1.15 * s, y + 0.45 * s, 0.17, INK)
        c.path([(x + 1.55 * math.cos(t), y + 1.55 * math.sin(t)) for t in np.radians(np.linspace(35, 85, 30) + (180 if s < 0 else 0))], color=INK, width=1.1, arrow="->")
    text(c, x, 0.55, "two electrons", INK, size="small")
    # the bar, to scale: 0.5 percent of 4.3 cm is 0.2 mm
    x, y, h = 11.0, 1.2, 4.3
    bar(c, x, y, 1.1, h, WALL, 0.6)
    c.segment((x - 0.55, y + h), (x + 0.55, y + h), color=KINETIC, width=0.6)
    text(c, x + 0.6, y + h - 0.02, "the rest", KINETIC, "right", gap=4)
    text(c, x, y + 0.5 * h, r"$\mathrm{N_2}$", INK)
    text(c, x, 0.55, "the energy", INK, size="small")
