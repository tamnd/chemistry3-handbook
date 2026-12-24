"""F6, Chapter 10, fig:dye-who-worked. The 7013 people of the works in Ludwigshafen in 1900 as one hundred people (gardner1915, page 198)."""

from _f6_10 import FULL, GREY, INK, SLIP, SOURCE, TODAY, W, figure, page, person, say

PLAIN = "#8A93A1"
STAFF = (("chemists", 148, SOURCE), ("engineers", 75, SLIP), ("commercial staff", 305, TODAY), ("workpeople", 6485, PLAIN))
TOTAL = sum(n for _, n, _ in STAFF)
SHARE = [round(100 * n / TOTAL) for _, n, _ in STAFF]
assert TOTAL == 7013 and sum(SHARE) == 99               # 2, 1, 4 and 92: one person is lost by rounding
SHARE[3] += 1                                           # 92.5 percent: we round this one up


@figure("f6-10-who-worked-there", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="One hundred busts without faces in five rows of twenty. Two are blue, chemists. One is orange, an engineer. Four are green, commercial staff. Ninety-three are grey, workpeople. The table says nothing about women.")
def who(c):
    page(c, FULL, 2.75)
    colours = [colour for (_, _, colour), n in zip(STAFF, SHARE, strict=True) for _ in range(n)]
    assert len(colours) == 100
    for k, colour in enumerate(colours):
        person(c, 0.42 + (W - 0.84) * (k % 20) / 19, 5.9 - 1.08 * (k // 20), colour, 0.6)
    x = 0.1
    for (name, n, colour), share in zip(STAFF, SHARE, strict=True):
        person(c, x + 0.3, 0.45, colour, 0.5)
        say(c, x + 0.7, 0.82, f"{name}, {n}", pos="right", color=colour if colour != PLAIN else INK)
        say(c, x + 0.7, 0.42, f"about {share} in 100", pos="right", color=GREY)
        x += {"chemists": 3.0, "engineers": 3.1, "commercial staff": 3.9}.get(name, 0)
