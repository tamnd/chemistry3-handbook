"""P1, Chapter 7, fig:per-diagonal. The subshells on a grid of n and l; the order of filling runs along the lines of equal n + l."""

from _p1_07 import BLOCK, LETTER, ORDER

from chb.figlib import WIDE, figure, tint


@figure("p1-07-diagonal-is-a-memory-aid", size=(WIDE, 3.3), kind="drawing",
        alt="A grid with a row for each shell from 1 to 7 and columns s, p, d and f. Slanted arrows run through the names from the "
            "upper right to the lower left: 1s; 2s; 2p, 3s; 3p, 4s; 3d, 4p, 5s; 4d, 5p, 6s; 4f, 5d, 6p, 7s; 5f, 6d, 7p.")
def diagonal(c):
    dx, dy = 1.55, 1.0

    def at(name):
        n, l = int(name[0]), LETTER.index(name[1])
        return dx * l, -dy * n
    used = ORDER[:19]
    assert used[-1] == "7p"
    total = {}
    for name in used:
        total.setdefault(int(name[0]) + LETTER.index(name[1]), []).append(name)
    for t, names in total.items():
        (x0, y0), (x1, y1) = at(names[0]), at(names[-1])
        assert [int(n[0]) for n in names] == sorted(int(n[0]) for n in names)
        c.arrow((x0 + 0.62 * dx, y0 + 0.62 * dy), (x1 - 0.62 * dx, y1 - 0.62 * dy), width=1.1, color="#5B6470")
        c.label((x0 + 0.66 * dx, y0 + 0.66 * dy), str(t) if t > 1 else r"n + \ell = 1", pos="right", gap=2)
    for name in used:
        x, y = at(name)
        c.rounded_rect(x - 0.42, y - 0.29, x + 0.42, y + 0.29, 0.1, fill=tint(BLOCK[name[1]], 0.75), color=BLOCK[name[1]], width=0.9)
        c.label((x, y), rf"\mathrm{{{name}}}", pos="centre")
    c.text((4.0 * dx + 0.2, -5.6), "found,", pos="right")
    c.text((4.0 * dx + 0.2, -6.2), "not proved", pos="right")
    c.view(-1.3, 9.0, -8.1, 0.2)
