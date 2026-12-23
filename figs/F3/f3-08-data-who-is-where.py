"""F3, Chapter 8, fig:two-data-who-is-where. The 24 fillings by source and by treatment, and the groups of the questions (a) to (d)."""

from _f3_08 import AIR, GAP, MADE, rows, tint

from chb.figlib import FULL, figure

LIST = [(r["from"], r["way"], r["electrified"] == "yes", r["date"][:4]) for r in rows("rayleigh-1894", "extract", "weighings.csv")]
COLUMNS = [("hot copper", False), ("hot iron", False), ("ferrous hydrate", False), ("hot iron", True)]
HEADS = [("hot copper", "1892"), ("hot iron", "1893, 1894"), ("ferrous", "hydrate, 1894"), ("hot iron and", "electricity")]
SOURCES = ["air", "nitric oxide", "nitrous oxide", "ammonium nitrite"]
COUNT = {(s, k): sum(1 for g, w, e, _ in LIST if g == s and (w, e) == COLUMNS[k]) for s in SOURCES for k in range(4)}
assert sum(COUNT.values()) == len(LIST) == 24
assert [COUNT["air", k] for k in range(4)] == [5, 4, 3, 2] and [COUNT[s, 1] for s in SOURCES[1:]] == [4, 2, 2] and COUNT["nitrous oxide", 3] == 2
assert {y for g, w, _, y in LIST if w == "hot copper"} == {"1892"} == {y for g, _, _, y in LIST if g == "air" and y < "1893"}
STEP, WIDTH = 0.62, 0.5
START = [0.0, 3.6, 6.7, 9.2]                      # the left edge of each column


def end(column, n):
    return START[column] + n * STEP - (STEP - WIDTH)


@figure("f3-08-data-who-is-where", size=(FULL, 2.85), kind="drawing",
        alt="Twenty-four cards in four rows and four columns. Air: five cards with hot copper, four with hot iron, three with ferrous hydrate, two with "
            "hot iron and electricity. Nitric oxide: four with hot iron. Nitrous oxide: two with hot iron and two with electricity. "
            "Ammonium nitrite: two with hot iron. Bars under the air mark the groups: (a) copper against iron and hydrate together, "
            "(b) copper against iron, (c) iron against hydrate. Under nitrous oxide: (d) the two pairs.")
def who_is_where(c):
    tops = {"air": 5.0, "nitric oxide": 2.0, "nitrous oxide": 1.05, "ammonium nitrite": -0.45}
    for (one, two), x in zip(HEADS, START, strict=True):
        c.text((x, 6.65), one, pos="right", gap=0, size="footnotesize")
        c.text((x, 6.2), two, pos="right", gap=0, size="footnotesize")
    for s, y in tops.items():
        colour = AIR if s == "air" else MADE
        c.text((-0.35, y + 0.33), s, pos="left", gap=0, color=colour, size="footnotesize")
        for k in range(4):
            for n in range(COUNT[s, k]):
                x = START[k] + n * STEP
                c.rounded_rect(x, y, x + WIDTH, y + 0.7, 0.08, fill=tint(colour, 0.7), color=colour, width=0.8)
    air = [end(k, COUNT["air", k]) for k in range(4)]
    for name, y, one, two in (("(a)", 4.6, (START[0], air[0]), (START[1], air[2])), ("(b)", 4.05, (START[0], air[0]), (START[1], air[1])),
                              ("(c)", 3.5, (START[1], air[1]), (START[2], air[2])),
                              ("(d)", 0.65, (START[1], end(1, 2)), (START[3], end(3, 2)))):
        for a, b in (one, two):
            c.path([(a, y), (b, y)], color=GAP, width=2.6)
        c.path([(one[1], y), (two[0], y)], color=GAP, width=0.7, dash="dotted")
        c.text((one[0], y), name, pos="left", gap=5, color=GAP, size="footnotesize")
