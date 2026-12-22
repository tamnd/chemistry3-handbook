"""P1, Chapter 14, fig:sti-summary. Three pulls between molecules, each in three views."""

from _p1_14 import EPS, HOT, PULL, celsius, dipoles, pull
from _p1_14b import water

from chb.figlib import FULL, elements, figure, tint

COLOURS = "real"
ROWS = (("argon", "argon", "clouds that lean", rf"-{EPS:.1f}", r"\mathrm{falls\ as}\ 1/r^6"),
        ("hydrogen chloride", "hydrogen chloride", "and poles that turn", f"-{2 * dipoles(1.08, 400):.1f}", r"\mathrm{falls\ as}\ 1/r^3"),
        ("water", "water", "and hydrogen bonds", r"\mathrm{about}\ {-}25", r"\mathrm{for\ one\ bond}"))
COLD, WARM = -210, 130


@figure("p1-14-summary-three-views", size=(FULL, 3.4), kind="three-views",
        alt="Three rows of three pictures. Argon boils at minus 186 degrees Celsius; two clouds lean the same way; minus 1.2 "
            "kilojoules per mole. Hydrogen chloride boils at minus 85; plus faces minus; minus 2.2 at best. Water boils at 100; "
            "a dashed line goes from a hydrogen to the next oxygen; about minus 25 for one bond.")
def summary_three_views(c):
    c.fixed = 1.0
    for x, words in ((2.1, "what you see"), (6.6, "what the particles do"), (11.1, "what the symbols say")):
        c.text((x, 7.75), words, pos="center")
    scale = lambda t: 0.3 + 3.6 * (t - COLD) / (WARM - COLD)
    for k, (name, words, pulls, energy, law) in enumerate(ROWS):
        y = 6.0 - 2.55 * k
        c.text((2.1, y + 0.85), words, pos="center")
        c.segment((scale(COLD), y), (scale(WARM), y), width=1.0)
        c.segment((scale(20), y - 0.16), (scale(20), y + 0.16), color="muted", width=1.6)
        c.text((scale(20), y - 0.45), "room", pos="center", size="footnotesize", color="muted")
        t = celsius(name)
        c.circle((scale(t), y), 0.13, fill=HOT, width=0.8)
        c.text((max(scale(t), 0.75), y + 0.38), f"{t:.0f} °C".replace("-", "−"), pos="center", size="footnotesize", color=HOT)
        c.text((6.6, y - 0.95), pulls, pos="center", size="footnotesize", color=PULL)
        c.label((11.1, y + 0.3), energy + r"\ \mathrm{kJ/mol}", pos="center")
        c.label((11.1, y - 0.35), law, pos="center")
        if k < 2:
            c.segment((0, y - 1.35), (13.0, y - 1.35), color="muted", width=0.5)
    y = 6.0
    for x in (5.6, 7.4):
        c.circle((x - 0.14, y), 0.6, fill=tint("#0F6868", 0.7), width=0.8)
        c.circle((x, y), 0.07, fill="ink", color=None)
        c.text((x - 0.52, y), "−", pos="center")
        c.text((x + 0.31, y), "+", pos="center")
    pull(c, (6.12, y), (6.6, y), width=1.8)
    y -= 2.55
    for x in (5.3, 7.3):
        elements.atom(c, (x + 0.62, y), "H", r=0.3, show="none")
        elements.atom(c, (x, y), "Cl", r=0.52, show="none")
        c.text((x, y), "−", pos="center", halo=False)
        c.text((x + 0.68, y), "+", pos="center", halo=False)
    pull(c, (6.25, y), (6.76, y), width=1.8)
    y -= 2.55
    water(c, (5.6, y), -52, r=0.42)
    water(c, (7.6, y), 0, r=0.42)
    pull(c, (6.27, y), (7.16, y), width=1.8)
    c.view(0, 13.0, -0.4, 8.0)
