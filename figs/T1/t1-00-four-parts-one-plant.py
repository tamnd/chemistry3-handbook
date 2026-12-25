"""T1, Introduction, fig:t1-four-parts-one-plant. The loop of ammonia, and where each part of the book asks its question."""

from _t1 import ENERGY, GREY, LINE, MASS, ROUND, page, words
from _t1_00 import PARTS
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.2
FRESH, BACK, PURGE, MADE = 100, 390, 10, 45            # moles, the plant of Section 5.4
assert FRESH + BACK - 2 * MADE + MADE == MADE + BACK + PURGE      # 4 mol of gas give 2 mol of ammonia
INKS = (MASS, "#1F6FB8", ENERGY, LINE)
ASKS = (("How much goes in,", "and how much out?"), ("What is gas here,", "and what is liquid?"), ("How much heat,", "and how fast?"), ("Does the whole", "fit, and pay?"))


def mark(c, x, y, k):
    c.circle((x, y), 0.27, fill=INKS[k], color="white", width=1.2)
    c.label((x, y), rf"\textbf{{{k + 1}}}", pos="center", math=False, gap=0, color="white")


@figure("t1-00-four-parts-one-plant", size=(FULL, H), kind="drawing",
        alt="A flow sheet of a loop. 100 moles of fresh gas meet 390 moles that come back, and 490 go into the box react. They go on to the box cool and separate, which sends 45 moles of ammonia down. The rest runs back over the top, and 10 moles leave as a purge. A dotted line goes round the whole. Four numbered discs mark the questions of the four parts: 1 at the mixing point, how much goes in and how much out; 2 at the separator, what is gas and what is liquid; 3 at the reactor, how much heat and how fast; 4 on the dotted line, does the whole fit, and does it pay.")
def plant(c):
    page(c, FULL, H)
    s = Sheet(c)
    y, top = 4.75, 6.95
    s.unit("mix", 3.45, y, "mix", w=1.3)
    s.unit("react", 6.75, y, "react", w=1.7)
    s.unit("part", 10.3, y, ["cool and", "separate"], w=2.0, h=1.05)
    s.go(None, (0.75, y), "mix")
    s.go(None, "mix", "react")
    s.go(None, "react", "part")
    s.go(None, "part", (10.3, 2.95), out="bottom")
    s.go(None, "part", "mix", kind="round", out="top", into="top", via=[(10.3, top), (3.45, top)])
    s.go(None, (10.3, top), (12.75, top), kind="gone")
    s.go(None, "react", (6.75, 3.0), kind="energy", out="bottom")
    words(c, 1.3, y + 0.38, f"{FRESH} mol")
    words(c, 5.0, y + 0.38, f"{FRESH + BACK} mol")
    words(c, 6.75, top - 0.36, f"{BACK} mol come back", colour=ROUND)
    words(c, 12.35, top + 0.36, f"{PURGE} mol", colour=GREY)
    words(c, 10.5, 3.52, f"{MADE} mol of", pos="right", gap=0)
    words(c, 10.5, 3.12, "ammonia", pos="right", gap=0)
    words(c, 6.95, 3.45, "heat", pos="right", colour=ENERGY, gap=0)
    s.around("mix", "react", "part", left=0.75, right=0.6, top=1.95, bottom=0.42)
    mark(c, 3.45, y - 0.42, 0)
    mark(c, 11.2, y + 0.72, 1)
    mark(c, 6.75, y + 0.72, 2)
    mark(c, 2.05, 6.3, 3)
    for k, ((name, chapters), ask) in enumerate(zip(PARTS, ASKS, strict=True)):
        x = (0.2, 3.8, 7.1, 10.35)[k]
        mark(c, x + 0.25, 2.1, k)
        words(c, x + 0.65, 2.1, f"Chapters {chapters[0]} to {chapters[-1]}" if len(chapters) > 2 else f"Chapters {chapters[0]}, {chapters[1]}", pos="right", colour=INKS[k], gap=0)
        words(c, x, 1.3, list(ask), pos="right", gap=0)
        words(c, x, 0.3, name, pos="right", colour=GREY, gap=0, size="small")
