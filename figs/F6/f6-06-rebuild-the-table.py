"""F6, Chapter 6, fig:atw-rebuild. The fifteen compounds with oxygen 5.5 and with oxygen 7. The still picture of the moving figure atw-rebuild-the-table."""

from _f6_06 import FULL, GREY, INK, SOURCE, TABLE, TODAY, WOOD, box, figure, page, say, tint, total


COLOURS = {0: GREY, 1: SOURCE, 2: WOOD}
ORDER = sorted(TABLE, key=lambda t: (t[2].count("O"), total(t[2])))
STEP = {n: [t for t in ORDER if t[2].count("O") == n] for n in (0, 1, 2)}
assert [len(STEP[n]) for n in (0, 1, 2)] == [6, 6, 3]


@figure("f6-06-rebuild-the-table", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Fifteen rows, one for each compound, over a scale of weights from 5 to 30. A dot shows the weight with oxygen 5.5 and "
            "an arrow goes to the weight with oxygen 7. Six rows without oxygen have a dot and no arrow. Six rows with one oxygen "
            "have an arrow of the length 1.5. Three rows with two oxygens have an arrow of the length 3.")
def rebuild_the_table(c):
    page(c, FULL, 3.5)
    X = lambda v: 5.2 + (v - 5) * 0.262
    y, low = 8.35, 1.0
    for v in range(5, 31, 5):
        c.segment((X(v), low), (X(v), 8.6), color=tint(GREY, 0.75), width=0.6)
        say(c, X(v), 0.7, str(v), color=GREY)
    say(c, 8.5, 0.25, "sum of the simple weights", color=GREY)
    for n, words in ((0, ["no oxygen:", "stands still"]), (1, ["one oxygen:", "one step"]), (2, ["two oxygens:", "two steps"])):
        ink, top = COLOURS[n], y + 0.23
        for name, _, atoms in STEP[n]:
            a, b = total(atoms), total(atoms, 7)
            assert abs(b - a - 1.5 * n) < 1e-9
            say(c, 0.1, y, name.replace("hydrogen from", "gas from"), pos="right")
            if n:
                c.path([(X(a), y), (X(b), y)], color=ink, width=2.0, arrow="->")
            c.circle((X(a), y), 0.09, n=24, color=ink, fill=ink)
            y -= 0.46
        box(c, 11.95, y + 0.26, 12.0, top, ink, None)
        say(c, 12.1, (top + y + 0.26) / 2 + 0.2, words, pos="right", color=ink if n else INK)
        y -= 0.12
    box(c, 7.75, 7.15, 11.55, 8.3, "white", GREY, 0.6)
    say(c, 7.95, 7.95, "dot: oxygen 5.5", pos="right")
    say(c, 7.95, 7.5, "arrow to: oxygen 7", pos="right")
