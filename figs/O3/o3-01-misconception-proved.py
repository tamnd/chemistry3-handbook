"""O3, Chapter 1: misconception proved."""

from _o3_01 import GREY, LEFT_OVER, MODELS, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-01-misconception-proved", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="A room with the sign: agrees with the products. In it stand the four models A1, A2, B and C, and seventeen empty "
            "dashed rings without a name. A dashed line inside the room, with the words after one more test, holds fewer of them, "
            "but still several.")
def misconception_proved(c):
    page(c, FULL, 2.25)
    c.rounded_rect(0.15, 0.15, 13.45, 5.0, 0.1, color=GREY, width=1.6, fill=tint(GREY, 0.97))
    words(c, 6.8, 5.35, "agrees with the products")
    c.rounded_rect(4.75, 0.4, 10.15, 4.2, 0.25, color=LEFT_OVER, width=1.3, dash="dashed", fill=tint(LEFT_OVER, 0.93))
    words(c, 7.45, 4.55, "after one more test", LEFT_OVER)
    named = {(5.5, 1.2): "A1", (6.75, 3.3): "A2", (1.35, 3.6): "B", (11.35, 1.3): "C"}
    rest = [(0.9, 1.9), (2.1, 0.95), (2.75, 2.65), (3.95, 1.1), (3.85, 3.75), (2.55, 4.15), (5.55, 2.55), (6.7, 1.95), (7.9, 1.05), (8.1, 2.65), (9.35, 1.75), (9.4, 3.4), (10.8, 3.0), (12.35, 2.35), (12.7, 1.0), (12.55, 3.85), (10.95, 4.3)]
    for p in rest:
        c.circle(p, 0.36, color=GREY, width=0.9, dash="dashed", fill="white")
    for p, n in named.items():
        c.circle(p, 0.38, fill=tint(MODELS[n[0]], 0.8), color=MODELS[n[0]], width=1.3)
        words(c, *p, n, MODELS[n[0]])
