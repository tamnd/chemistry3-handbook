"""M1, Chapter 13, fig:hrd-check-share. The volume of one gram for four samples of polypropylene."""

from _m1_13 import CRYSTAL, LOOSE, ONE, Scale, dot, page, tangle, words

from chb.figlib import FULL, figure


V = Scale(0.6, 12.4, 1.02, 1.18)
TANGLE, CRYST = 1 / 0.855, 1 / 0.946
SAMPLES = {"K": 1.147, "L": 1.113, "M": 1.085, "N": 1.030}
assert [round((TANGLE - v) / (TANGLE - CRYST), 2) for v in SAMPLES.values()] == [0.20, 0.50, 0.75, 1.24]


@figure("m1-13-check-share", size=(FULL * 0.95, 1.7), kind="graph",
        alt="A scale of the volume of one gram from 1.02 to 1.18 cubic centimetres. The pure crystal is at 1.057 and the pure tangle at 1.170, with ten equal steps between them. Sample N is at "
            "1.030, M at 1.085, L at 1.113 and K at 1.147.")
def gram(c):
    page(c, FULL * 0.95, 1.7)
    y = 1.7
    V.axis(c, y, [], name="")
    for k in range(9):
        v = 1.02 + 0.02 * k
        c.segment((V(v), y - 0.07), (V(v), y + 0.07), color="ink", width=0.8)
        words(c, V(v), y - 0.4, f"{v:.2f}")
    words(c, V(1.10), y - 1.15, "volume of one gram, cm³")
    c.segment((V(CRYST), y + 0.75), (V(TANGLE), y + 0.75), color=CRYSTAL, width=1.2)
    for k in range(11):
        x = V(CRYST) + (V(TANGLE) - V(CRYST)) * k / 10
        c.segment((x, y + 0.6), (x, y + 0.9), color=CRYSTAL, width=1.2)
    words(c, V(CRYST), y + 1.4, "pure crystal", CRYSTAL)
    words(c, V(TANGLE), y + 1.4, "pure tangle", LOOSE)
    for name, v in SAMPLES.items():
        dot(c, (V(v), y), "circle", ONE, r=0.12)
        words(c, V(v), y + 0.33, name, ONE)
