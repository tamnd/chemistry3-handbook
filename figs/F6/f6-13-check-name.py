"""F6, Chapter 13, fig:nmt-check-name. Check question: five people, three questions, empty fields."""

from _f6_13 import FULL, GREY, SOFT, bold, figure, page, rect, say

NAMES = (("Alice Ball", "Honolulu, 1915"), ("Kikunae Ikeda", "Tokyo, 1908"), ("Umetaro Suzuki", "Tokyo, 1911"), ("Chika Kuroda", "Tokyo, 1918"), ("Prafulla Chandra Ray", "Calcutta, 1896"))
COLUMNS = (("Who did it?", 4.15, 6.65), ("Who printed it?", 6.75, 9.45), ("Whose name did it get?", 9.55, 13.35))


@figure("f6-13-check-name", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="A table with five rows and three empty columns. The rows are Alice Ball, Kikunae Ikeda, Umetaro Suzuki, Chika Kuroda and Prafulla Chandra Ray, each with a place and a year. The columns are: who did it, who printed it, whose "
            "name did it get.")
def names(c):
    page(c, FULL, 2.2)
    rect(c, 4.1, 4.75, 13.4, 5.45, None, "#F1F3F6", 0)
    for q, x0, x1 in COLUMNS:
        say(c, (x0 + x1) / 2, 5.1, bold(q))
    for r, (name, place) in enumerate(NAMES):
        y = 3.85 - 0.93 * r
        say(c, 0.1, y + 0.63, [bold(name), place], pos="right", lead=0.4)
        for _, x0, x1 in COLUMNS:
            rect(c, x0, y + 0.05, x1, y + 0.85, SOFT, "white", 0.9)
    c.segment((0.05, 4.75), (4.0, 4.75), color=GREY, width=0.6)
