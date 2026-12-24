"""F6, Chapter 10, fig:dye-three-sources. Land under indigo about 1897 in three sources, in one unit."""

from _f6_10 import CROP, FULL, GREY, INK, SOFT, SOURCE, bold, dot, figure, page, rect, say, tint

KM2 = 0.0040468564                                      # square kilometres in one acre
ROWS = (("a lecture on the report of 1901", "India, mean of 1893 to 1898", "1,406,000 acres", 1406000 * KM2), ("the official tables", "India, season 1896-97", "1,608,901 acres", CROP["1896-97"][0] * KM2),
        ("the official tables", "India, season 1897-98", "1,339,099 acres", CROP["1897-98"][0] * KM2), ("an encyclopedia page", "the world, ``mainly'' India, 1897", "7000 km$^2$", 7000.0))
assert [round(v, -1) for *_, v in ROWS] == [5690, 6510, 5420, 7000]


@figure("f6-10-three-sources-three-numbers", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Four rows with four columns: who says it, what is counted, as printed, in square kilometres. A lecture on the report of 1901: India, mean of 1893 to 1898, 1,406,000 acres, 5690. The official tables: India 1896-97, 1,608,901 acres, 6510; "
            "India 1897-98, 1,339,099 acres, 5420. An encyclopedia page: the world, mainly India, 1897, 7000 square kilometres.")
def three_sources(c):
    page(c, FULL, 2.1)
    for x, words in ((0.1, "who says it"), (4.35, "what is counted"), (8.75, "as printed"), (11.2, "in km$^2$")):
        say(c, x, 4.95, bold(words), pos="right")
    c.segment((0.05, 4.6), (13.4, 4.6), color=GREY, width=1.1)
    for k, (who, what, printed, v) in enumerate(ROWS):
        y = 4.1 - 0.92 * k
        say(c, 0.1, y, who, pos="right")
        say(c, 4.35, y, what, pos="right", color=SOURCE)
        dot(c, 8.58, y, "source", r=0.07)
        say(c, 8.75, y, printed, pos="right")
        rect(c, 11.2, y - 0.32, 11.2 + 2.1 * v / 7000, y - 0.16, INK, tint(INK, 0.4), 0.6)
        say(c, 11.2, y + 0.08, f"{v:.0f}" if v == 7000 else f"{round(v, -1):.0f}", pos="right")
        c.segment((0.05, y - 0.5), (13.4, y - 0.5), color=SOFT, width=0.6)
    say(c, 0.1, 0.3, "blue dot: as printed; black: made equal by us, 1 acre = 0.004047 km$^2$", pos="right", color=GREY)
