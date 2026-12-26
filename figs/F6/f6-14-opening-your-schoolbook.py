"""F6, Chapter 14, fig:wim-opening. An open schoolbook with empty frames for the people who have a name in it."""

from _f6_14 import CREAM, FULL, GREY, SOFT, WOOD, figure, page, rect, say


@figure("f6-14-opening-your-schoolbook", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="An open book. On its two pages stand lines of print and five empty frames, as for portraits. Under four of them stand the words: a law, a number, a burner, a ring. Under the fifth stands a question mark.")
def book(c):
    page(c, FULL, 2.35)
    mid, foot, top = 6.73, 0.35, 5.6
    for s in (-1, 1):
        c.polygon([(mid, foot), (mid + s * 0.9, foot + 0.18), (mid + s * 5.6, foot), (mid + s * 5.6, top - 0.18), (mid + s * 0.9, top), (mid, top - 0.2)], color=WOOD, fill=CREAM, width=1.2)
    c.segment((mid, foot), (mid, top - 0.2), color=WOOD, width=1.6)
    frames = ((2.15, 3.6, "a law"), (4.6, 1.35, "a number"), (7.9, 3.6, "a burner"), (10.3, 1.35, "a ring"), (11.0, 3.6, "?"))
    for x0, x1 in ((1.55, 5.9), (7.4, 11.9)):
        for k in range(15):
            y = 5.05 - 0.29 * k
            a, b = x0, x1
            for u, v, _ in frames:
                if v - 0.55 < y < v + 1.6 and x0 <= u <= x1:
                    if u - x0 < 1.4:
                        a = max(a, u + 1.0)
                    else:
                        b = min(b, u - 0.85)
            if b - a > 0.5:
                c.segment((a, y), (b, y), color=SOFT, width=1.6)
    for u, v, words in frames:
        rect(c, u - 0.55, v, u + 0.55, v + 1.4, GREY, "white", 1.1, dash="dashed")
        say(c, u, v - 0.24, words, color=GREY)
