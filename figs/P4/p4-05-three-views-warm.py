"""P4, Chapter 5, fig:war-three-views. Warm and cold: two sticks, two crowds with a few that have much energy, two pairs of 1/T."""

import random

from _p4_05 import COLD, FULL, INK, NIGHT, READY, WARM, card, factor, math, page, stick, text, tint

from chb.figlib import figure

H = 2.75
RATIO = factor(100, 0, 40)
assert 250 < RATIO < 300 and round(1000 / 273.15, 2) == 3.66 and round(1000 / 313.15, 2) == 3.19


def crowd(c, x0, y0, w, h, ready, colour, seed):
    """Small discs with arrows. The ready ones are purple with a long arrow."""
    rng = random.Random(seed)
    nx, ny = 6, 3
    places = [(i, j) for i in range(nx) for j in range(ny)]
    chosen = set(rng.sample(places, ready))
    card(c, x0, y0, x0 + w, y0 + h, color=colour, fill=tint(colour, 0.93))
    for i, j in places:
        x = x0 + (i + 0.5) * w / nx + rng.uniform(-0.05, 0.05)
        y = y0 + (j + 0.5) * h / ny + rng.uniform(-0.06, 0.06)
        big = (i, j) in chosen
        a = rng.uniform(0, 2 * math.pi)
        l = 0.45 if big else 0.27                      # noqa: E741
        c.arrow((x, y), (x + l * math.cos(a), y + l * math.sin(a)), color=READY if big else "muted", width=1.1 if big else 0.6)
        c.circle((x, y), 0.1, n=30, color=READY if big else INK, fill=tint(READY, 0.2) if big else tint(INK, 0.75), width=0.6)


@figure("p4-05-three-views-warm", size=(FULL, H), kind="three-views",
        alt="Three pictures side by side, warm above and cold below. What you see: a bright stick and a dull one. What the particles do: "
            "eighteen molecules in each box, five with much energy in the warm one and one in the cold one. What the symbols say: 1000 over T "
            "is 3.19 for 40 degrees and 3.66 for 0 degrees.")
def three_views(c):
    page(c, FULL, H)
    for x, words in ((1.9, "what you see"), (6.45, "what the particles do"), (11.3, "what the symbols say")):
        text(c, x, 6.6, words)
    for y, light, ready, colour, name, t, seed in ((4.65, 1.0, 5, WARM, "warm", 40, 4), (1.5, 0.2, 1, COLD, "cold", 0, 9)):
        card(c, 0.1, y - 1.15, 3.7, y + 1.45, color=INK, fill=NIGHT)
        stick(c, 1.9, y + 0.15, light, length=2.3, w=0.34)
        text(c, 1.9, y - 0.85, name, "white")
        crowd(c, 4.35, y - 1.15, 4.2, 2.6, ready, colour, seed)
        up = 0.25 if t else -0.3
        text(c, 11.3, y + 0.85 + up, f"${t}\\,^\\circ\\mathrm{{C}}$", colour)
        c.label((11.3, y - 0.05 + up), rf"\frac{{1}}{{T}} = {1 / (t + 273.15) * 1000:.2f}\times10^{{-3}}\,\mathrm{{K^{{-1}}}}", pos="center")
    c.label((11.3, 3.12), r"\ln k = \ln A - \frac{E_\mathrm{a}}{R}\cdot\frac{1}{T}", pos="center")
