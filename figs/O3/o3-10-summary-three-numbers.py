"""O3, Chapter 10, fig:may-summary. From three numbers to a time, with one example, and four questions."""

from _o3_10 import CENTRE, GREY, IN, OUT, clock, half_life, ion, lgk, number_box, page, partner, two_digits, words

from chb.figlib import FULL, figure

H = 2.9
N, S = partner("styrene", "dichloromethane")
LG = lgk("styrene", 0.0)


@figure("o3-10-summary-three-numbers", size=(FULL, H), kind="drawing",
        alt="A way from left to right: E of the cation, N and the slope of the partner in its solvent; lg k = slope times (N + E); k; the half-life. Under each step is the example "
            "of styrene with E = 0: 0.78, 0.95, 0.74, 5.5 and 0.13 s. Below are four questions about the atom, the liquid, the ceiling and the room.")
def summary(c):
    page(c, FULL, H)
    y = 5.55
    number_box(c, 1.75, y + 0.72, 3.2, 1.15, ["the cation:", "$E = 0$"], OUT)
    number_box(c, 1.75, y - 0.72, 3.2, 1.45, ["the partner in its liquid:", f"$N = {N:.2f}$, $s_\\mathrm{{N}} = {S:.2f}$"], IN)
    number_box(c, 6.0, y, 3.5, 1.45, [r"$\lg k = s_\mathrm{N}\,(N + E)$", f"$= {LG:.2f}$"], GREY, line=0.55, strong=True)
    number_box(c, 9.35, y, 2.0, 1.45, [f"$k = {two_digits(10 ** LG)}$", "L/(mol s)"], GREY, line=0.5)
    number_box(c, 12.15, y, 2.4, 1.45, ["half after", clock(half_life(10 ** LG))], CENTRE, line=0.5)
    for a, b in ((3.4, 4.2), (7.8, 8.3), (10.4, 10.9)):
        c.arrow((a, y), (b, y), color="ink", width=1.2)
    words(c, 6.0, 4.35, "styrene, 1 mol/L", "mutedtext")
    words(c, 0.2, 3.35, "And before you believe it:", pos="right")
    for k, t in enumerate(("Is it a bond to a carbon atom?", "Which liquid is it?", r"Is $k$ below the ceiling?", "Is there room for the partner?")):
        x, z = 0.5 + 6.6 * (k % 2), 2.35 - 1.05 * (k // 2)
        ion(c, x, z, str(k + 1), CENTRE)
        words(c, x + 0.5, z, t, pos="right")
