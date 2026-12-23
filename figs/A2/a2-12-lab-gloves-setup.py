"""A2, Chapter 12, fig:hnd-lab-gloves. The table of the home lab from above."""

from _a2_12 import FULL, SKIN, figure, glove, page, tint, words

COLOURS = "real"


@figure("a2-12-lab-gloves-setup", size=(FULL, 3.2), aspect="auto", kind="apparatus",
        alt="A table from above. A towel lies on it at the left. Two forearms go under the towel from the lower edge, and under it lie two gloves, drawn with broken edges: the tool, a right "
            "glove, and the glove of this round. At the right, behind a standing book, lie the list, a pencil and the folded slips. The person who feels sits below, with free eyes.")
def table(c):
    page(c, FULL, 3.2)
    c.rounded_rect(0.4, 1.75, 13.06, 7.3, 0.15, color="#B08A55", fill=tint("#D9B98A", 0.55), width=1.2, layer=0)
    c.rounded_rect(1.0, 2.6, 8.0, 6.9, 0.2, color="#5B7FA6", fill="#DCE8F4", width=1.2, layer=0)
    for y in (2.85, 6.65):
        c.segment((1.15, y), (7.85, y), color="#5B7FA6", width=1.0)
    for x, m, label in ((3.0, 1, ("the tool:", "a right glove")), (6.0, -1, ("this round:", "right or left?"))):
        glove(c, x, 3.75, m, 1.0, fill=tint("#D9A15F", 0.55), cuff=tint("#8A5A34", 0.6), width=1.2)
        for j, t in enumerate(label):
            words(c, x, 6.38 - 0.4 * j, t)
    for x in (3.0, 6.0):
        c.path([(x - 0.3, 0.9), (x + 0.3, 0.9), (x + 0.28, 2.6), (x - 0.28, 2.6)], closed=True, fill=SKIN[1], color="ink", width=0.9)
    words(c, 4.5, 3.1, "towel over all", "mutedtext")
    c.path([(8.75, 2.3), (9.05, 2.3), (9.05, 6.9), (8.75, 6.9)], closed=True, fill="#86198F", color="ink", width=0.8)
    words(c, 8.9, 7.65, "a standing book", "mutedtext")
    c.path([(9.7, 3.4), (11.5, 3.4), (11.5, 6.6), (9.7, 6.6)], closed=True, fill="white", color="ink", width=0.8)
    words(c, 10.6, 6.3, "the list")
    for k in range(10):
        c.segment((9.95, 5.9 - 0.25 * k), (11.25, 5.9 - 0.25 * k), color="light", width=0.8)
    c.segment((11.8, 6.4), (12.3, 4.7), color="#B45309", width=3.0)
    for x, y in ((11.95 + 0.55 * (k % 2), 4.25 - 0.4 * (k // 2) - 0.12 * (k % 2)) for k in range(10)):
        c.path([(x - 0.18, y - 0.13), (x + 0.18, y - 0.13), (x + 0.18, y + 0.13), (x - 0.18, y + 0.13)], closed=True, fill="white", color="ink", width=0.8)
    words(c, 10.8, 2.6, "ten slips")
    words(c, 4.5, 0.45, "one feels: the eyes are free")
    words(c, 11.0, 0.45, "one deals and writes")
