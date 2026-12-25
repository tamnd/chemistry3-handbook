"""O3, Chapter 3: papers in a row."""

from _o3_03_draw import FULL, page, box, CENTRE, GREY, LOAN, PUSH, words, figure


@figure("o3-03-papers-in-a-row", size=(FULL, 2.55), aspect="auto", kind="map",
        alt="A line of years with six cards. 2001, loan: loans lead to the gap form. 2003, push: crowding is causing it. "
            "2003, loan: a rebuttal. 2007, push: the push dominates. 2023, loan: without loans almost no hill. 2025, neither: "
            "no single part is the cause.")
def papers_in_a_row(c):
    page(c, FULL, 2.55)
    c.arrow((0.2, 3.2), (13.4, 3.2), color=GREY, width=1.0)
    cards = (("2001", ["the loan \"leads to\"", "the gap form"], LOAN, 1.35, 1), ("2003", ["the push is", "\"causing\" it"], PUSH, 3.5, -1), ("2003", ["a \"rebuttal\"", "of the push"], LOAN, 5.65, 1),
             ("2007", ["the push \"dominates\"", "the hill"], PUSH, 7.8, -1), ("2023", ["without loans", "almost no hill"], LOAN, 9.95, 1), ("2025", ["no single part", "is the cause"], CENTRE, 12.05, -1))
    for year, rows, ink, x, s in cards:
        y = 3.2 + s * 1.65
        box(c, x + (0.2 if x < 2 else 0), y, 3.0 if len(rows[0]) > 18 else 2.5, 1.25, rows, colour=ink)
        c.segment((x, 3.2), (x, y - s * 0.62), color=ink, width=0.9)
        c.circle((x, 3.2), 0.09, fill=ink, color=ink)
        words(c, x + 0.18, 3.2 - s * 0.33, year, ink, pos="right")
    words(c, 13.35, 6.1, "loan: brown", LOAN, pos="left")
    words(c, 0.2, 0.3, "push: blue-grey", PUSH, pos="right")
