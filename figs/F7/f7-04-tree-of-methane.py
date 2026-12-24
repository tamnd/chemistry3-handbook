"""F7, Chapter 4, fig:mtb-tree-methane. The kinds of subgroups of the 24 moves of methane, found by closing all pairs of moves."""

from collections import Counter

from _f7 import page
from _f7_04 import DARK, MIRROR, PAPER, SHADE, TURN
from _f7_groups import GROUP, index, kind, mul

from chb.figlib import FULL, figure

KINDS = {(1, 0, 0): "C1", (2, 1, 0): "Cs", (2, 0, 0): "C2", (3, 0, 0): "C3", (4, 2, 0): "C2v", (4, 0, 2): "S4", (4, 0, 0): "D2", (6, 3, 0): "C3v", (8, 2, 2): "D2d",
         (12, 0, 0): "T", (24, 6, 6): "Td"}                                     # moves, mirrors, improper turns
AT = {"C1": (6.6, 0), "Cs": (7.45, 1), "C2": (5.4, 1), "C3": (11.7, 2), "D2": (3.6, 3), "S4": (5.4, 3), "C2v": (7.4, 3), "C3v": (10.3, 4), "D2d": (5.4, 5),
      "T": (12.2, 6), "Td": (7.6, 7)}
LINES = {("C1", "Cs"), ("C1", "C2"), ("C1", "C3"), ("Cs", "C2v"), ("Cs", "C3v"), ("C2", "C2v"), ("C2", "S4"), ("C2", "D2"), ("C3", "C3v"), ("C3", "T"), ("C2v", "D2d"),
         ("D2", "D2d"), ("D2", "T"), ("S4", "D2d"), ("C3v", "Td"), ("D2d", "Td"), ("T", "Td")}
TEXT = {"C1": "C_1", "Cs": r"C_\mathrm{s}", "C2": "C_2", "C3": "C_3", "D2": "D_2", "S4": "S_4", "C2v": r"C_{2\mathrm{v}}", "C3v": r"C_{3\mathrm{v}}", "D2d": r"D_{2\mathrm{d}}",
        "T": "T", "Td": r"T_\mathrm{d}"}


def subgroups():
    g = GROUP["Td"]
    n = len(g)
    times = [[index(g, mul(a, b)) for b in g] for a in g]
    one = next(i for i in range(n) if kind(g[i]) == "E")
    found = set()
    for a in range(n):
        for b in range(a, n):
            have, new = {one}, {one}
            while new:
                new = {times[x][s] for x in new for s in (a, b)} - have
                have |= new
            found.add(frozenset(have))

    def name(s):
        many = Counter(kind(g[i])[0] for i in s)
        return KINDS[len(s), many["s"], many["S"]]
    return {s: name(s) for s in found}


@figure("f7-04-tree-of-methane", size=(FULL, 3.5), kind="drawing",
        alt="A tree with eleven signs on eight levels, for subgroups with 1, 2, 3, 4, 6, 8, 12 and 24 moves. C 1 at the bottom, once. C s six times and C 2 three times. C 3 four times. D 2 once, S 4 three times, C 2 v three times. C 3 v four times. D 2 d three times. T once. T d at the top. Lines join each group to the next larger ones that contain it.")
def tree(c):
    page(c, FULL, 3.5)
    kinds = subgroups()
    many = Counter(kinds.values())
    assert len(kinds) == 30 and set(many) == set(AT)
    lines = {(a, b) for s, a in kinds.items() for t, b in kinds.items() if s < t and not any(s < u < t for u in kinds)}
    assert lines == LINES

    def spot(name):
        x, level = AT[name]
        return x, 0.75 + 1.07 * level
    for a, b in LINES:
        (x, y), (u, v) = spot(a), spot(b)
        c.segment((x, y), (u, v), color="muted", width=0.9)
    c.text((0.2, 8.65), "moves", pos="right", gap=0, size="small", tick=True, color="mutedtext")
    for level, n in enumerate((1, 2, 3, 4, 6, 8, 12, 24)):
        c.text((1.0, 0.75 + 1.07 * level - (0.15 if n == 24 else 0)), str(n), tick=True)
    for name in AT:
        x, y = spot(name)
        size = next(len(s) for s, k in kinds.items() if k == name)
        assert size == (1, 2, 3, 4, 6, 8, 12, 24)[AT[name][1]]
        turns = name in ("C2", "C3", "D2", "T")
        c.circle((x, y), 0.42, color=TURN if turns else MIRROR if name in ("Cs", "C2v", "C3v") else DARK, fill=PAPER if turns else "white" if name != "Td" else SHADE, width=1.3)
        c.label((x, y), TEXT[name], pos="center", size="small")
        c.text((x + 0.47, y + (0.26 if name == "Cs" else -0.26)), str(many[name]), pos="right", gap=0, size="footnotesize", tick=True, color="mutedtext")
