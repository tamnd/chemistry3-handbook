"""P1, Chapter 7, fig:per-rooms-and-floors. The orbitals from 1s to 4p as rooms, in the order in which they fill."""

from _p1_07 import BLOCK, LETTER, ORDER, ROOMS

from chb.figlib import FULL, figure, tint


@figure("p1-07-rooms-and-floors", size=(FULL, 3.4), kind="drawing",
        alt="Rows of boxes at rising heights. From the bottom: 1s one box, 2s one, 2p three, 3s one, 3p three, 4s one, 3d five, "
            "4p three. The 3d boxes stand a little above the 4s box, and there is a wide gap between 1s and 2s.")
def rooms_and_floors(c):
    height = {"1s": 0.0, "2s": 2.0, "2p": 2.8, "3s": 4.4, "3p": 5.2, "4s": 6.55, "3d": 7.15, "4p": 7.95}
    assert list(height) == ORDER[:8] and sorted(height.values()) == list(height.values())
    left, u, total = {"s": 1.6, "p": 3.7, "d": 7.2}, 0.62, 0
    for name, y in height.items():
        kind, x = name[1], left[name[1]]
        for k in range(ROOMS[kind]):
            c.polygon([(x + u * k, y), (x + u * (k + 1), y), (x + u * (k + 1), y + u), (x + u * k, y + u)],
                      fill=tint(BLOCK[kind], 0.75), color=BLOCK[kind], width=1.0)
        c.label((x, y + u / 2), rf"\mathrm{{{name}}}", pos="left", gap=4)
        total += 2 * ROOMS[kind]
        c.text((11.6, y + u / 2), str(total), pos="right", size="small")
    assert total == 36
    c.arrow((0.2, 0), (0.2, 8.6), width=1.0)
    c.text((0.2, 8.6), "filled later", pos="above", gap=3)
    c.text((11.6, 8.75), "electrons, when full", pos="above", gap=0, size="small")
    for kind, x in left.items():
        c.text((x + u * ROOMS[kind] / 2, -0.15), f"{2 * ROOMS[kind]} electrons", pos="below", gap=4, size="small")
    assert LETTER[:3] == "spd"
    c.view(-0.9, 13.7, -0.9, 9.3)
