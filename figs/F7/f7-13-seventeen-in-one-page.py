"""F7, Chapter 13, fig:wlp-seventeen. All 17 plane groups with one motif."""

from _f7_13 import GROUPS, MIRROR, TURN, cloth, page

from chb.figlib import FULL, figure

SIZE = {"p1": 0.5, "p2": 0.42, "pm": 0.4, "pg": 0.42, "p3": 0.3, "p6": 0.22, "p3m1": 0.24, "p31m": 0.24, "p6mm": 0.17, "p4mm": 0.24, "p4gm": 0.24, "c2mm": 0.24, "p2mm": 0.3}


@figure("f7-13-seventeen-in-one-page", size=(FULL, 3.55), kind="drawing",
        alt="Seventeen small frames, each with the same flag repeated by the moves of one plane group. Blue flags come from turns and steps, orange flags from a mirror or a glide. Under each frame stands the name.")
def f(c):
    page(c, FULL, 3.55)
    for k, name in enumerate(GROUPS):
        x, y = 0.1 + 2.24 * (k % 6), 6.35 - 2.95 * (k // 6)
        a = 1.35 if GROUPS[name]["lattice"] in ("hexagonal", "square") else 1.1 if name in ("p2gg", "p2mg", "p2mm", "c2mm") else 0.95
        cloth(c, name, (x, y, x + 2.06, y + 2.5), a, both=(TURN, MIRROR), origin=(x + 0.25, y + 0.2), at=(0.11, 0.07) if name != "p6mm" else (0.3, 0.06), size=SIZE.get(name, 0.3))
        c.text((x + 1.03, y - 0.22), name, size="small")
    x = 0.1 + 2.24 * 5
    for y, color, words in ((2.0, TURN, "turn"), (1.35, MIRROR, "mirror")):
        c.path([(x, y), (x + 0.42, y), (x, y + 0.22)], closed=True, color=None, fill=color)
        c.text((x + 0.55, y + 0.08), words, size="small", pos="right")
