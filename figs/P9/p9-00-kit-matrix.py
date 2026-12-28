"""P9, The kit, fig:p9-kit-matrix. Which lab at home uses which thing."""

from _p9_00 import FULL, GREY, figure, materials, tint, words

STUFF, LABS = materials()
LABS = tuple(sorted(LABS))
NAMES = {1: ("boxes of", "energy"), 2: ("fates", "with dice"), 6: ("collision", "or pair"), 10: ("paper in", "a window"), 11: ("two", "strips"), 13: ("cabbage", "print"), 14: ("two dishes", "of cress")}
GROUPS = [("from a desk", [("sheets of paper", ("paper",)), ("scissors, blunt ends", ("scissors",)), ("one die, 12 mm or more", ("dice",)), ("sticky tape", ("sticky-tape",))]),
          ("from the kitchen", [("cold tap water", ("water",)), ("a paper bag", ("paper-bag",)), ("two coffee filters", ("coffee-filter",)), ("flat plastic dishes", ("plastic-dish",)), ("a clear plastic sheet", ("plastic-sheet",)),
                                ("safety glasses, two", ("safety-glasses",))]),
          ("from a food shop", [("red cabbage, 100 g", ("red-cabbage",)), ("cress seeds, 80", ("cress-seeds",))])]
SHOWN = {name for _, rows in GROUPS for _, names in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert LABS == (1, 2, 6, 10, 11, 13, 14) == tuple(NAMES), LABS
SAY = "; ".join(f"{name} in {', '.join(map(str, sorted(set().union(*(STUFF[n] for n in names)))))}" for _, rows in GROUPS for name, names in rows)
DX, DY = 1.41, 0.4


@figure("p9-00-kit-matrix", size=(FULL, 2.9), aspect="auto", kind="map",
        alt="A table of dots with twelve rows of things against the seven chapters that have a lab at home: 1, 2, 6, 10, 11, 13 and 14. A dot means that the lab of the chapter uses the thing: " + SAY + ".")
def views(c):
    end = len(LABS) * DX
    for k, ch in enumerate(LABS):
        words(c, (k + 0.5) * DX, 0.95, f"Ch. {ch}", size="small", color="accent")
        for j, t in enumerate(NAMES[ch]):
            words(c, (k + 0.5) * DX, 0.53 - 0.37 * j, t, size="small", color=GREY)
    k = 0
    for head, rows in GROUPS:
        words(c, -3.45, -(k + 0.8) * DY, head, pos="right", size="small", color="accent")
        k += 1
        for i, (name, names) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-3.55, y - DY / 2), (end, y - DY / 2), (end, y + DY / 2), (-3.55, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            words(c, -0.05, y, name, pos="left", size="small")
            for j, ch in enumerate(LABS):
                c.point(((j + 0.5) * DX, y), color="accent" if ch in used else "light", r=2.2 if ch in used else 0.8)
            k += 1
    c.view(-3.6, end + 0.1, -(k + 0.3) * DY, 1.2)
