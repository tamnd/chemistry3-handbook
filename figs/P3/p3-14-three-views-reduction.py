"""P3, Chapter 14, fig:cou-three-views-reduction. The fire, the way of an oxygen atom, and the energies."""

from _p3_14 import (
    CARBON,
    FULL,
    METAL,
    OXYGEN,
    PAY,
    SUM,
    UP,
    bow,
    co,
    co2,
    figure,
    gibbs,
    level,
    page,
    solid,
    step,
    tint,
    words,
)

H = 3.3


@figure("p3-14-three-views-reduction", size=(FULL, H), kind="three-views",
        alt="Left: a clay furnace with charcoal and pieces of ore, and drops of tin at its bottom. Middle: carbon monoxide takes an oxygen atom from the ore and leaves as carbon dioxide; at the coal carbon "
            "dioxide becomes two carbon monoxide. Right: an arrow up by 367, an arrow down by 400, and the sum of minus 33 kilojoules per mole.")
def views(c):
    page(c, FULL, H)
    for x, t in ((2.0, "what you see"), (6.8, "what the atoms do"), (11.4, "what the energy does")):
        words(c, (x, 8.0), t)
    for x in (4.15, 9.4):
        c.segment((x, 0.3), (x, 8.1), color="light", width=0.8)
    # the furnace
    clay = "#B45309"
    c.path([(0.5, 1.0), (0.9, 6.2), (1.35, 6.2), (1.15, 1.7), (2.85, 1.7), (2.65, 6.2), (3.1, 6.2), (3.5, 1.0)], closed=True, color=clay, fill=tint(clay, 0.75), width=1.0)
    c.path([(1.18, 1.75), (1.33, 5.4), (2.67, 5.4), (2.82, 1.75)], closed=True, color=None, fill=tint("#F97316", 0.75))
    for k, (x, y) in enumerate(((1.5, 4.9), (2.0, 5.1), (2.4, 4.8), (1.6, 4.3), (2.2, 4.3), (1.5, 3.6), (1.95, 3.8), (2.4, 3.6), (1.7, 3.0), (2.3, 3.0))):
        ore = k % 3 == 1
        c.path([(x - 0.2, y - 0.1), (x - 0.08, y + 0.18), (x + 0.16, y + 0.15), (x + 0.21, y - 0.08), (x, y - 0.2)], closed=True,
               color="#5B3A1E" if ore else CARBON, fill="#A16207" if ore else CARBON, width=0.6)
    for x, y in ((1.7, 2.45), (2.2, 2.3)):
        c.circle((x, y), 0.08, color=METAL, fill=tint(METAL, 0.6), width=0.7)
    c.path([(1.2, 1.75), (1.25, 1.95), (2.75, 1.95), (2.8, 1.75)], closed=True, color=METAL, fill=tint(METAL, 0.55), width=0.8)
    c.arrow((2.0, 6.0), (2.0, 6.9), color="muted", width=1.0)
    words(c, (2.0, 7.2), "gas", colour="mutedtext", size="footnotesize")
    words(c, (2.0, 0.55), "tin runs together", size="footnotesize")
    # the atoms
    solid(c, (4.75, 1.4), ["omoomo", "omoomo", "omoom"], {"m": METAL, "o": OXYGEN}, 0.16)
    words(c, (5.55, 0.8), "ore", size="footnotesize")
    solid(c, (7.65, 1.4), ["ccccc", "ccccc", " cccc"], {"c": CARBON}, 0.16)
    words(c, (8.3, 0.8), "coal", size="footnotesize")
    co(c, (7.0, 6.2))
    co(c, (7.55, 6.55), turn=0.7)
    co2(c, (6.8, 3.55), turn=0.1)
    bow(c, [(6.5, 6.2), (5.5, 5.6), (5.2, 4.2), (5.4, 2.7)], CARBON)
    bow(c, [(5.75, 2.55), (5.95, 3.15), (6.35, 3.5)], OXYGEN)
    bow(c, [(7.25, 3.5), (7.8, 3.2), (8.0, 2.6)], OXYGEN)
    bow(c, [(8.45, 2.6), (8.8, 4.3), (8.55, 5.7), (7.95, 6.35)], CARBON)
    words(c, (6.75, 7.1), r"$\ce{CO}$ and $\ce{CO}$", size="footnotesize")
    words(c, (6.8, 4.2), r"$\ce{CO2}$", size="footnotesize")
    words(c, (6.8, 5.05), ["one oxygen", "atom goes over"], size="footnotesize", gap=0.36, colour=OXYGEN)
    # the energy
    up, down = -gibbs("SnO2", 1000), gibbs("CO", 1000)
    k = 0.0135

    def y(g):
        return 1.9 + k * g

    level(c, 9.8, 10.9, y(0))
    level(c, 10.7, 12.2, y(up))
    level(c, 12.0, 13.2, y(up + down))
    level(c, 10.9, 13.2, y(0), dash="dotted", colour="muted")
    step(c, 10.8, y(0), y(up), UP)
    step(c, 12.1, y(up), y(up + down), PAY)
    words(c, (10.75, 4.4), f"$+{up:.1f}$", pos="left", colour=UP)
    words(c, (12.2, 4.4), f"$-{-down:.1f}$", pos="right", colour=PAY)
    words(c, (11.9, 0.85), f"sum $-{-(up + down):.1f}$ kJ/mol", colour=SUM, size="footnotesize")
