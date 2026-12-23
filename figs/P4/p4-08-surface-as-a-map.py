"""P4, Chapter 8, fig:pas-surface-as-a-map. The computed map of three hydrogen atoms in a row."""

from _p4_08 import FULL, INK, LAND, PASS, SMALL, TOP_AT, USED, energy, frame, math, page, pl, text, the_map

from chb.figlib import figure

W, H = 0.95 * FULL, 3.6
NAMED = ((10, (171, 80)), (10, (80, 171)), (20, (143, 80)), (20, (80, 143)), (50, (150, 97)), (100, (150, 112)), (200, (155, 143)), (300, (175, 170)), (400, (215, 212)), (50, (185, 60)))
assert abs(energy(TOP_AT, TOP_AT) - 41.6) < 0.05


@figure("p4-08-surface-as-a-map", size=(W, H), kind="map",
        alt="A square map with the distance a on the lower axis and b on the other, both from 50 to 260 picometres. Lines of equal energy from 10 to 400 kilojoules per mole. One valley runs to "
            "the right at b equal to 74, one runs up at a equal to 74. They meet at a bend near 93 and 93, where the pass is marked. The upper right is a high plain, the lower left a wall.")
def surface(c):
    page(c, W, H)
    f = frame(c, (50, 260), (50, 260), (1.9, 0.95, 9.9, 8.55))
    f.axes("a", "", r"\mathrm{pm}", "", xticks=(50, 100, 150, 200, 250), yticks=(50, 100, 150, 200, 250), grid=False, over=0.25)
    c.label((1.75, 8.72), r"b\;(\mathrm{pm})", pos="left", gap=0)
    the_map(c, f)
    for v, near in NAMED:
        q = min((tuple(r) for u in pl.contour(energy, (50, 260, 50, 260), v, n=84) for r in u), key=lambda r: math.dist(r, near))
        c.text(f(*q), str(v), pos="center", size=SMALL, color=LAND, halo=True)
    c.circle(f(TOP_AT, TOP_AT), 0.14, n=30, color=PASS, fill="white", width=1.6)
    c.arrow((4.65, 4.05), f(TOP_AT + 4.5, TOP_AT + 4.5), color=PASS, width=1.0)
    text(c, 4.7, 4.15, "the pass", PASS, "above", gap=0)
    text(c, 8.4, 1.95, "start", INK, "center")
    text(c, 2.83, 7.6, "end", INK, "center")
    text(c, 8.6, 7.75, "plain: three", INK, "center")
    text(c, 8.6, 7.33, "single atoms", INK, "center")
    text(c, 2.45, 1.3, "wall", INK, "center")
    c.text((10.15, 1.86), r"$a$ large, $b$ short", pos="right", gap=0, size=SMALL, color=USED)
    c.text((10.15, 8.3), r"$a$ and $b$ large", pos="right", gap=0, size=SMALL, color=INK)
    c.text((10.15, 7.55), "numbers: energy", pos="right", gap=0, size=SMALL, color=LAND)
    c.text((10.15, 7.15), "in kJ/mol", pos="right", gap=0, size=SMALL, color=LAND)
