"""O1, If you gave up before, fig:o1-week-plan. What to read in each of six weeks, and what each day is for."""

from _o1 import page
from _o1_08 import words

from chb.figlib import FULL, figure, tint

H = 3.35
WEEKS = [(1, "Chapter 4", "arrows: tail and head"), (2, "Chapter 7", "the hill and the pass"), (3, "Chapter 8", "one comes, one goes"),
         (4, "Chapter 8", "two ways, and which one"), (5, "Chapter 9", "a group and a proton go"), (6, "Chapter 14", "the map from memory")]
DAYS = [("1", ("a new", "section")), ("2", ("a new", "section")), ("3", ("a new", "section")), ("4", ("from", "memory")),
        ("5", ("two", "problems")), ("6", ("old", "questions")), ("7", ("free", ""))]
COLOUR = {0: "#1D4ED8", 3: "#BE123C", 4: "#0F6868", 5: "#B45309", 6: "#9CA3AF"}
MINUTES = 30 * 6 * len(WEEKS)
assert MINUTES == 18 * 60


@figure("o1-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A plan in two parts. The weeks: week 1 Chapter 4, week 2 Chapter 7, weeks 3 and 4 Chapter 8, week 5 Chapter 9, week 6 Chapter 14 with the "
            "map from memory. The days of each week, 30 minutes each: days 1 to 3 a new section, day 4 from memory, with a closed book and an "
            "empty sheet, day 5 two problems, day 6 old questions, day 7 free.")
def plan(c):
    page(c, FULL, H)
    words(c, 0.1, 8.1, "the weeks", "accent", "right")
    for k, (week, chapter, what) in enumerate(WEEKS):
        x, y = 0.1 + 4.45 * (k % 3), 6.35 - 1.65 * (k // 3)
        c.rounded_rect(x, y, x + 4.25, y + 1.4, 0.12, fill=tint("accent", 0.93), color="accent", width=0.8)
        c.circle((x + 0.45, y + 0.95), 0.27, fill="white", color="accent", width=0.9)
        words(c, x + 0.45, y + 0.95, str(week))
        words(c, x + 0.9, y + 0.95, chapter, "ink", "right")
        words(c, x + 0.2, y + 0.35, what, "ink", "right", size="small")
    words(c, 0.1, 4.0, "the days of each week, 30 minutes each", "accent", "right")
    for k, (day, lines) in enumerate(DAYS):
        x, colour = 0.1 + 1.905 * k, COLOUR[max(j for j in COLOUR if j <= k)]
        c.rounded_rect(x, 1.0, x + 1.77, 3.55, 0.12, fill=tint(colour, 0.88), color=colour, width=0.9)
        words(c, x + 0.885, 3.15, "day " + day, colour)
        for i, t in enumerate(lines):
            if t:
                words(c, x + 0.885, 2.35 - 0.45 * i, t, size="small")
    c.path([(0.985, 0.9), (0.985, 0.45), (6.7, 0.45), (6.7, 0.9)], color="#BE123C", width=0.9, arrow="->")
    words(c, 7.0, 0.45, "days 1 to 3 again, without the book", "#BE123C", "right", size="small")
