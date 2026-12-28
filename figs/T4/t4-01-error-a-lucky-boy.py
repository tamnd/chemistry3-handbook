"""T4, Chapter 1, wrong idea. The story as it is told, and the months as Perkin told them (gardner1915, pages 150 to 155)."""

from _t4_01 import FULL, GREY, MAUVE, RIGHT, WRONG, arrow, cross, figure, flask, hook, page, panel, person, words, works

COLOURS = "real"
H = 2.95
MONTHS = [(0, "Easter 1856", "the flask"), (4, "August 1856", "the patent"), (14, "June 1857", "the works is begun"), (20, "December 1857", "the first dye is sold")]


@figure("t4-01-error-a-lucky-boy", size=(FULL, H), kind="drawing",
        alt="Above, with a cross, a boy, a flask and a works follow each other with short arrows. Below, with a hook, a line of twenty months from Easter 1856 to December 1857 with the flask, the patent in August 1856, the works begun in June 1857 and the first dye sold in December 1857. Between them stand the words: samples to dyers, money of the father, vessels nobody had built.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 4.25, 13.35, 7.35, colour=WRONG)
    cross(c, 0.65, 6.8, 0.2, width=2.2)
    person(c, 3.0, 4.75, 2.0, MAUVE)
    flask(c, 6.4, 4.75, 1.7)
    works(c, 9.6, 4.75, 0.9)
    arrow(c, [(3.8, 5.6), (5.4, 5.6)], colour=GREY, width=1.8)
    arrow(c, [(7.4, 5.6), (9.2, 5.6)], colour=GREY, width=1.8)
    panel(c, 0.1, 0.1, 13.35, 4.0, colour=RIGHT)
    hook(c, 0.65, 3.55, 0.22, width=2.2)
    at = lambda m: 1.6 + 0.5 * m
    c.path([(1.2, 1.9), (12.9, 1.9)], arrow="->", width=1.2)
    for m in range(21):
        c.segment((at(m), 1.8), (at(m), 1.9), width=0.7)
    for m, when, what in MONTHS:
        c.circle((at(m), 1.9), 0.13, color="ink", width=1.0, fill=MAUVE)
        words(c, at(m) - (0.15 if m == 20 else 0), 1.1, [when, what])
    for x, t in ((3.6, ["pieces of silk", "go to a dyer"]), (6.6, ["the father", "gives money"]), (10.0, ["vessels that nobody", "had built before"])):
        words(c, x, 2.85, t, colour=RIGHT)
