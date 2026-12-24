"""O2, Chapter 9, fig:bnz-naphthalene. The three drawings of naphthalene, and two measured lengths (wikipedianaphthalene2026)."""

from _o2_09 import BRICK, OUT, THREE, fused, page, resonance, words

from chb.figlib import FULL, figure

H = 3.05


@figure("o2-09-naphthalene-three-drawings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, three drawings of naphthalene with double-headed arrows between them. The bond from place 1 to place 2 is double in the first and the second, the bond from place 2 to place 3 "
            "only in the third. Below, the ring system without double bonds and with the measured lengths: 137 pm between 1 and 2, 142 pm between 2 and 3.")
def three(c):
    page(c, FULL, H)
    y, two = 6.35, {"1-2": BRICK, "2-3": OUT}
    for x, d in zip((2.05, 6.73, 11.41), THREE, strict=True):
        fused(c, x, y, d, 0.95, 1.3, colours=two)
    resonance(c, 3.95, y, 0.88, width=1.4)
    resonance(c, 8.63, y, 0.88, width=1.4)
    p = fused(c, 6.0, 2.2, (), 1.45, 1.3, colours=two)
    for n, dx, dy in (("1", 0, 0.32), ("2", 0.3, 0.1), ("3", 0.3, -0.1)):
        words(c, p[n][0] + dx, p[n][1] + dy, f"${n}$", "muted")
    m, k = (p["1"] + p["2"]) / 2, (p["2"] + p["3"]) / 2
    words(c, m[0] + 0.25, m[1] + 0.35, r"$137\ \mathrm{pm}$", BRICK, "right")
    words(c, k[0] + 0.25, k[1], r"$142\ \mathrm{pm}$", OUT, "right")
