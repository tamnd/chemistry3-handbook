"""Q1, Chapter 6, fig:spi-singlet-below-triplet. Helium 1s2s: no push, the push of two clouds, the split by the sign, and the measured levels."""

from _q1_06 import FULL, GREY, INK, KINETIC, POTENTIAL, RYDBERG, page, prices, read, text

from chb.figlib import figure

H = 3.0
# J and K for the functions 1s and 2s of the charge 2, in hartree: 17/81 Z and 16/729 Z
J, K, E0 = (round(v, 2) for v in (4 * RYDBERG * 17 / 81, 4 * RYDBERG * 16 / 729, -5 * RYDBERG))      # rounded as in the text
GROUND = -sum(prices()["He"])
LEVEL = {r["term"]: GROUND + float(r["level_eV"]) for r in read("helium-levels") if r["configuration"] == "1s.2s"}
assert [round(v, 2) for v in (J, K, E0, E0 + J, E0 + J - K, E0 + J + K)] == [11.42, 1.19, -68.03, -56.61, -57.80, -55.42]
assert round(LEVEL["3S"], 2) == -59.19 and round(LEVEL["1S"], 2) == -58.39


@figure("q1-06-singlet-below-triplet", size=(FULL, H), kind="energy-profile",
        alt="Levels in electronvolts from left to right. No push: minus 68.03. With the push of two clouds: minus 56.61. The split by the sign: singlet minus 55.42, triplet minus 57.80. "
            "Measured: singlet minus 58.39, triplet minus 59.19.")
def levels(c):
    page(c, FULL, H)
    lo, hi, y0, y1 = -70, -53, 0.95, 7.0
    Y = lambda e: y0 + (e - lo) * (y1 - y0) / (hi - lo)
    c.path([(1.15, y0), (1.15, y1 + 0.2)], color=INK, width=0.7, arrow="->")
    text(c, 1.15, y1 + 0.2, "energy, eV", INK, "right", gap=4)
    for e in (-70, -65, -60, -55):
        c.tick((1.15, Y(e)), (1, 0))
        text(c, 1.15, Y(e), f"$-{-e}$", INK, "left", gap=4)

    def level(x, e, col, words, up=True, w=1.7):
        c.segment((x, Y(e)), (x + w, Y(e)), color=col, width=2.2)
        text(c, x + w / 2, Y(e), words, col, "above" if up else "below", gap=3)

    m = lambda e: f"$-{-e:.2f}$"
    level(1.7, E0, INK, m(E0))
    level(4.6, E0 + J, INK, m(E0 + J))
    c.segment((3.4, Y(E0)), (4.6, Y(E0 + J)), color=GREY, width=0.7, dash="dashed")
    c.arrow((4.0, Y(E0)), (4.0, Y(E0 + J) - 0.05), color=POTENTIAL, width=1.2)
    text(c, 4.0, Y(E0 + 0.42 * J), "$J$ = 11.42", POTENTIAL, "right", gap=4)
    for s, name in ((1, "singlet"), (-1, "triplet")):
        e = E0 + J + s * K
        level(7.6, e, KINETIC if s < 0 else INK, name + " " + m(e), s > 0, 2.1)
        c.segment((6.3, Y(E0 + J)), (7.6, Y(e)), color=GREY, width=0.7, dash="dashed")
    c.segment((8.65, Y(E0 + J - K)), (8.65, Y(E0 + J + K)), color=POTENTIAL, width=1.0)
    text(c, 8.65, Y(E0 + J), "$2K$ = 2.38", POTENTIAL, "right", gap=4)
    for t, name, up in (("1S", "singlet", True), ("3S", "triplet", False)):
        level(11.1, LEVEL[t], INK if up else KINETIC, name + " " + m(LEVEL[t]), up, 2.1)
    for x, w in ((2.55, "no push"), (5.45, "two clouds"), (8.65, "the sign"), (12.15, "measured")):
        text(c, x, 0.35, w, INK, size="small")
