"""F3, Chapter 12, fig:awt-orange-tree. Where the water of the juice gets its heavy hydrogen: the tree loses more of the light water.
Beside it a juice that was thickened and filled up with tap water. The counts of the dots are made up; the two deltas are those of
refs/possolo2015.yaml, example E33."""

from _f3_12 import DELTA, HEAVY, JUICE, LIGHT, tint, tumbler

from chb.figlib import FULL, figure

COLOURS = "real"
IN, OUT = (12, 2), (9, 1)                 # molecules, heavy ones among them
STAY = (IN[0] - OUT[0], IN[1] - OUT[1])
assert STAY == (3, 1) and OUT[1] / OUT[0] < IN[1] / IN[0] < STAY[1] / STAY[0]
LEAF, BARK, EARTH = "#8FB37A", "#8A6B4A", "#C9BE9F"


def dots(c, places, heavy):
    """Molecules of water: a full dot for a heavy one, an open circle for a light one."""
    for k, (x, y) in enumerate(places):
        if k in heavy:
            c.circle((x, y), 3.2, fill=HEAVY, color=HEAVY, width=0.6)
        else:
            c.circle((x, y), 2.6, fill="white", color=LIGHT, width=1.0)


@figure("f3-12-orange-tree", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Left, an orange tree. Twelve molecules of rain water, two of them heavy, go in at the roots. Nine molecules, one of them heavy, leave the leaves as "
            "vapour. Three stay in the fruit, and one of them is heavy. Right, two glasses that look the same. One is juice from the fruit, with a delta of plus "
            "16.2 per mill. The other is juice that was thickened and filled up with tap water, which has minus 16.8 per mill.")
def orange_tree(c):
    c.view(0, 381.6, 0, 205.2)
    # the ground and the tree
    c.polygon([(0, 14), (206, 14), (206, 50), (0, 50)], fill=tint(EARTH, 0.35), color=None)
    c.polygon([(97, 48), (107, 48), (105, 92), (99, 92)], fill=BARK, color=None)
    for x, y in ((80, 38), (94, 31), (110, 31), (124, 38)):
        c.path([(102, 50), ((102 + x) / 2, 44), (x, y)], color=BARK, width=2.0)
    for x, y, r in ((78, 108, 25), (126, 108, 25), (102, 126, 29), (102, 100, 24)):
        c.circle((x, y), r, fill=LEAF, color=None)
    for x, y in ((70, 104), (120, 94), (108, 142), (87, 128)):
        c.circle((x, y), 5.5, fill="#F0962E", color="#B5651D", width=0.6)
    # water in
    dots(c, [(8 + 9 * (k % 6), 34 - 10 * (k // 6)) for k in range(IN[0])], {2, 9})
    c.arrow((61, 29), (76, 34), color="ink", width=1.1)
    c.text((8, 60), "rain water", pos="right", gap=0)
    # vapour out
    dots(c, [(76 + 13 * (k % 5) + 6 * (k // 5), 176 + 10 * (k // 5)) for k in range(OUT[0])], {6})
    for x in (78, 102, 126):
        c.arrow((x, 157 if x == 102 else 136), (x, 170), color="ink", width=0.9)
    c.text((66, 181), "vapour", pos="left", gap=0)
    # what stays, in one fruit seen large
    c.circle((184, 104), 20, fill=tint("#F0962E", 0.55), color="#B5651D", width=0.9)
    c.segment((125.5, 94), (165, 97), color="#B5651D", width=0.5)
    c.segment((123, 99), (170, 118), color="#B5651D", width=0.5)
    dots(c, [(176, 99), (192, 99), (184, 113)], {2})
    c.text((184, 75), "in the fruit", gap=0)
    # the two glasses
    for x, name, line, delta in ((258, "pressed", "water from the fruit", DELTA["juice"]), (340, "refilled", "water from the tap", DELTA["tap"])):
        tumbler(c, x, 72, 46, 60, JUICE)
        c.text((x, 143), name, gap=0)
        c.text((x, 58), line, gap=0, size="footnotesize")
        c.text((x, 42), f"{'+' if delta > 0 else '−'}{abs(delta)} ‰", gap=0, color=HEAVY if delta > 0 else LIGHT)
    c.segment((216, 20), (216, 196), color="light", width=0.8)
    c.text((299, 181), "two glasses of juice", gap=0)
    # the key
    dots(c, [(232, 22)], {0})
    c.text((239, 22), "heavy", pos="right", gap=0)
    dots(c, [(290, 22)], set())
    c.text((297, 22), "light water", pos="right", gap=0)
