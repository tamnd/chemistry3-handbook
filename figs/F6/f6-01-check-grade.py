"""F6, Chapter 1, fig:fcm-check-grade. Three heaps for a check: 100 kg with 2 percent, 15 kg with 10 percent, 3 kg with 40 percent."""

from _f6_01 import FULL, GREEN, GREY, STONE, figure, lump, page, random, say

HEAPS = (("A", 100, 2), ("B", 15, 10), ("C", 3, 40))


def heap(c, x, y, mass, share, seed):
    """A heap whose area goes with its mass; the share of green pieces is the share of malachite."""
    h = 2.9 * (mass / 100) ** 0.5
    r, rnd = 0.135, random.Random(seed)
    rows, places = int(h / (1.7 * r)), []
    for i in range(max(rows, 2)):
        n = max(int((2.1 * h * (1 - i * 1.7 * r / h)) / (2 * r)), 1)
        places += [(x + (k - (n - 1) / 2) * 2 * r, y + 0.13 + 1.7 * r * i) for k in range(n)]
    green = set(rnd.sample(range(len(places)), max(round(len(places) * share / 100), 1)))
    for k, (u, v) in enumerate(places):
        lump(c, u, v, r * 1.12, GREEN if k in green else STONE, seed=k, k=0.1 if k in green else 0.45)


@figure("f6-01-check-grade", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three heaps of ore. A: 100 kilograms with 2 percent of malachite. B: 15 kilograms with 10 percent. C: 3 kilograms with 40 percent.")
def grade(c):
    page(c, FULL, 2.0)
    say(c, 13.3, 4.6, "green: malachite", pos="left", color=GREEN)
    say(c, 13.3, 4.15, "grey: other stone", pos="left", color=GREY)
    for (name, mass, share), x in zip(HEAPS, (3.6, 8.7, 11.8), strict=True):
        heap(c, x, 1.4, mass, share, seed=mass)
        c.segment((x - (3.3 if name == "A" else 1.5), 1.4), (x + (3.3 if name == "A" else 1.5), 1.4), color=GREY, width=1.0)
        say(c, x, 1.0, rf"\textbf{{{name}}}: {mass} kg")
        say(c, x, 0.5, rf"{share} percent", color=GREEN)
