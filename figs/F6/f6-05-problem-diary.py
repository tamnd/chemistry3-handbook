"""F6, Chapter 5, fig:tpo-two-diaries. Two invented diaries about the gas in 100 grains of the red powder."""

from _f6_05 import CREAM, FULL, GREY, W, WOOD, box, figure, page, say

DAYS = (("Monday", "7.1", ""), ("Tuesday", "7.6", ""), ("Wednesday", "10.2", "a drop rolled away"), ("Thursday", "7.3", ""), ("Friday", "7.5", ""), ("Saturday", "7.2", ""))
assert round(sum(float(d[1]) for d in DAYS), 1) == 46.9


@figure("f6-05-problem-diary", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="Two pages. First diary, grains of gas from 100 grains: Monday 7.1, Tuesday 7.6, Wednesday 10.2 with the remark: a drop "
            "rolled away; Thursday 7.3, Friday 7.5, Saturday 7.2. Second diary: one line, 7.4 after several runs.")
def problem_diary(c):
    page(c, FULL, 2.65)
    for x0, x1, head in ((0.1, 7.6, "The first diary"), (8.0, W - 0.1, "The second diary")):
        box(c, x0, 0.15, x1, 6.55, CREAM, WOOD, 1.0)
        say(c, x0 + 0.35, 6.1, rf"\textbf{{{head}}}", pos="right", color=WOOD)
        say(c, x0 + 0.35, 5.6, "Gas from 100 grains, in grains", pos="right", color=GREY)
        c.segment((x0 + 0.3, 5.28), (x1 - 0.3, 5.28), color=WOOD, width=0.6)
    for k, (day, value, words) in enumerate(DAYS):
        y = 4.8 - 0.78 * k
        say(c, 0.5, y, day, pos="right", size="normalsize")
        say(c, 3.9, y, value, pos="left", size="normalsize")
        say(c, 4.25, y, words, pos="right")
    say(c, 8.4, 4.0, "7.4, after several runs", pos="right", size="normalsize")
