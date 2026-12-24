"""F7, Chapter 4, fig:mtb-classes-methane. One picture for each of the five classes of methane."""

from _f7 import IMPROPER, MIRROR, SAME, TURN, axis, page, plane
from _f7_01 import MARKED, methane
from _f7_groups import GROUP, classes, kind

from chb.figlib import FULL, figure

SHOW = ((1, "E", "E", SAME), (8, "C_3", "C3", TURN), (3, "C_2", "C2", TURN), (6, "S_4", "S4", IMPROPER), (6, r"\sigma_\mathrm{d}", "s", MIRROR))


@figure("f7-04-classes-of-methane", size=(FULL, 2.2), kind="molecule-3d",
        alt="Five pictures of methane with a number under each. E, 1 move. A blue axis of order 3 through one hydrogen atom, 8 moves. A blue axis of order 2 between the hydrogen atoms, 3 moves. A green axis of an improper turn of order 4 on the same line, 6 moves. An orange plane through two hydrogen atoms, 6 moves.")
def five(c):
    page(c, FULL, 2.2)
    g = GROUP["Td"]
    sizes = {kind(g[s[0]]).split("^")[0]: len(s) for s in classes(g)}
    assert sizes == {key: n for n, _, key, _ in SHOW} and sum(sizes.values()) == 24 and all(24 % n == 0 for n in sizes.values())
    for k, (n, name, key, color) in enumerate(SHOW):
        at = (1.4 + 2.67 * k, 3.35)
        v = (24, 16, 0.72, at)
        parts = methane(c, v, MARKED, 0.95)
        if key == "C3":
            parts += axis(c, MARKED[0], 3, *v, half=1.8)
        elif key == "C2":
            parts += axis(c, (0, 1, 0), 2, *v, half=1.7)
        elif key == "S4":
            parts += axis(c, (0, 1, 0), 4, *v, half=1.7, improper=True)
        elif key == "s":
            parts += plane(c, (1, -1, 0), *v, half=1.5, up=(1, 1, 0))
        for _, draw in sorted(parts, key=lambda p: p[0]):
            draw()
        c.label((at[0], 0.95), (str(n) if n > 1 else "") + name, pos="center", color=color)
        c.text((at[0], 0.4), f"{n} move" + ("s" if n > 1 else ""), size="small", tick=True)
