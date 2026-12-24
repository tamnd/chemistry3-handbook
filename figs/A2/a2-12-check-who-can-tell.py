"""A2, Chapter 12, fig:hnd-check-who. Five experiments for the check question, without the answers."""

from _a2_12 import CARBON, FULL, GREY, LIGHT, ONE, OTHER, Sheet, bottle, dial, figure, glove, page, words

TEXT = (("density of the", "pure liquid"), ("carbon lines in", "a stronger magnet"), ("the angle of", "turned light"),
        ("a column: its solid", "has one hand"), ("a column: its solid", "has both, 1 to 1"))


@figure("a2-12-check-who-can-tell", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Five numbered frames. 1: a bottle on a balance, density of the pure liquid. 2: carbon lines in a stronger magnet. 3: a dial with a turned line, the angle of "
            "turned light. 4: a column whose solid has one hand, drawn as right gloves. 5: a column whose solid has both hands one to one, right and left gloves.")
def who(c):
    page(c, FULL, 2.35)
    w = 13.46 / 5
    for k, two in enumerate(TEXT):
        x0, m = k * w + 0.05, k * w + w / 2
        c.rounded_rect(x0, 1.05, x0 + w - 0.1, 5.9, 0.12, color=GREY, width=0.8, fill="white")
        c.circle((x0 + 0.38, 5.5), 0.25, color="ink", fill="white", width=1.0)
        words(c, x0 + 0.38, 5.5, str(k + 1))
        for j, t in enumerate(two):
            words(c, m, 0.72 - 0.42 * j, t)
        if k == 0:
            bottle(c, m, 2.0, "liquid", 0.95)
            c.path([(m - 1.0, 1.4), (m + 1.0, 1.4), (m + 0.85, 1.95), (m - 0.85, 1.95)], closed=True, fill="#C4C9D0", color="ink", width=0.9)
        elif k == 1:
            s = Sheet(c, (x0 + 0.25, x0 + w - 0.35, 1.7, 4.3), 210, 0, None, (), "", CARBON, mark=False)
            for v in (199.9, 146.7, 135.4, 110.5, 43.1, 31.2, 20.5):
                s.bar(v, 0.9, width=1.4)
        elif k == 2:
            dial(c, m, 3.1, 35, 0.95, LIGHT)
        else:
            c.path([(m - 0.72, 5.2), (m - 0.72, 1.35), (m + 0.72, 1.35), (m + 0.72, 5.2)], color="ink", width=1.4)
            for i in range(4):
                for j in (-1, 1):
                    m2 = 1 if k == 3 else (1 if (i + (j > 0)) % 2 else -1)
                    glove(c, m + 0.34 * j, 1.5 + 0.88 * i, m2, 0.38, fill=ONE if m2 == 1 else OTHER, cuff=None, width=0.8)
