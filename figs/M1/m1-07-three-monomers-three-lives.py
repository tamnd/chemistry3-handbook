"""M1, Chapter 7: three monomers three lives."""

from _m1_07 import LIVES, NAMES, page, tint, words

from chb.figlib import FULL, figure


H = 1.85


@figure("m1-07-three-monomers-three-lives", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three groups of bars for three monomers. The life: 0.042, 0.086 and 0.19 seconds. The units in each second: 228, 559 and 858. The units for "
            "each start: 9.7, 48 and 163.")
def three_lives(c):
    page(c, FULL, H)
    groups = (("life of a chain in s", 1, ("0.042", "0.086", "0.19")), ("units in each second", 2, ("228", "559", "858")), ("units for each start", 3, ("9.7", "48", "163")))
    for k, name in enumerate(LIVES):
        words(c, 3.35, 3.35 - 0.85 * k, NAMES[name][0], NAMES[name][1], "left")
    for g, (title, j, shown) in enumerate(groups):
        x, w = 3.65 + 3.35 * g, 1.75
        words(c, x, 4.2, title, pos="right")
        most = max(v[j] for v in LIVES.values())
        c.segment((x, 1.2), (x, 3.8), color="ink", width=0.9)
        for k, (name, v) in enumerate(LIVES.items()):
            y, ink = 3.35 - 0.85 * k, NAMES[name][1]
            c.polygon([(x, y - 0.24), (x + w * v[j] / most, y - 0.24), (x + w * v[j] / most, y + 0.24), (x, y + 0.24)], fill=tint(ink, 0.4), color=ink, width=1.0)
            words(c, x + w * v[j] / most + 0.1, y, shown[k], pos="right")
    for x, t in ((6.75, r"$\times$"), (10.1, "$=$")):
        words(c, x, 0.65, t)
    for x, t in ((4.7, "seconds"), (8.35, "units per second"), (11.7, "units")):
        words(c, x, 0.65, t, "mutedtext")
