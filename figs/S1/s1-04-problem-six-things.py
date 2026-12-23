"""S1, Chapter 4, fig:wet-problem-six-things. Six things under one drop each."""

from _s1 import Art, card, drop, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-problem-six-things", size=(FULL, 3.1), kind="drawing",
        alt="Six cards with one falling drop over each thing: a window of glass, a violet shirt, a green rubber boot, a sheet of paper, a metal pan, and a pink towel.")
def problem_six_things(c):
    page(c, FULL, 3.1)
    for k, (n, m) in enumerate((("window", "glass"), ("shirt", "cloth"), ("boot", "rubber"), ("sheet", "paper"), ("pan", "metal"), ("towel", "wool"))):
        x, y = 0.05 + 4.48 * (k % 3), 3.95 - 3.9 * (k // 3)
        card(c, x, y, x + 4.35, y + 3.8, fill="#FFF6E3")
        a = Art(c, (x + (1.75 if n == "pan" else 2.17), y + 0.2), 1.05)
        thing(a, n, m)
        drop(a, (0, 2.75), 0.2)
