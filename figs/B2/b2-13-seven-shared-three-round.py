"""B2, Chapter 13, seven shared three round."""

from _b2_13 import DOWN, GREY, UP, lines, page, panel, words

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-13-seven-shared-three-round", size=(FULL, H), kind="story",
        alt="Six stations from glucose to pyruvate, one under the other. Between glucose and glucose 6-phosphate, between fructose 6-phosphate and its bisphosphate, and between phosphoenolpyruvate and pyruvate a brown arrow leads down on the left and a blue one leads up on the right. In the two other gaps one grey arrow has two heads: step 2, and steps 4 to 9.")
def f(c):
    page(c, FULL, H)
    names = ("glucose", "glucose 6-phosphate", "fructose 6-phosphate", "fructose 1,6-bisphosphate", "phosphoenolpyruvate", "pyruvate")
    ys = [8.4 - 1.56 * k for k in range(6)]
    x = 6.7
    for y, t in zip(ys, names, strict=True):
        panel(c, x - 2.3, y - 0.29, x + 2.3, y + 0.29, GREY)
        words(c, x, y, t)
    own = {0: (["step 1", "spends an ATP"], ["water takes", "the phosphate off"]), 2: (["step 3", "spends an ATP"], ["water takes", "the phosphate off"]),
           4: (["step 10", "makes an ATP"], ["over oxaloacetate:", "spends an ATP and a GTP"])}
    shared = {1: "step 2, both ways", 3: "steps 4 to 9, both ways"}
    for k in range(5):
        a, b = ys[k] - 0.36, ys[k + 1] + 0.36
        if k in own:
            c.arrow((x - 1.3, a), (x - 1.3, b), color=DOWN, width=2.4)
            c.arrow((x + 1.3, b), (x + 1.3, a), color=UP, width=2.4)
            lines(c, x - 1.6, (a + b) / 2, own[k][0], DOWN, pos="left")
            lines(c, x + 1.6, (a + b) / 2, own[k][1], UP, pos="right")
        else:
            c.arrow((x, a), (x, b), color=GREY, width=1.6, both=True)
            words(c, x + 0.25, (a + b) / 2, shared[k], GREY, pos="right")
    words(c, 1.7, 8.4, "way down", DOWN)
    words(c, 11.7, 8.4, "way up", UP)
