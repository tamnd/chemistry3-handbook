"""T4, Chapter 5: a hundred nitrogen atoms of a person in 2020"""

from _t4_05 import figure, FULL, GREY, NITROGEN, page, says, tint, words, works

H = 2.5


@figure("t4-05-half-of-your-nitrogen", size=(FULL, H), kind="particles",
        alt="A chain of a hundred nitrogen atoms. 48 are blue and went through a works, 52 are white and came with bacteria, lightning and saltpetre. It is a mean for the world in 2020.")
def f(c):
    page(c, FULL, H)
    many = 48
    order = [(37 * i + 11) % 100 for i in range(100)]
    spots = [(1.0 + 0.62 * (i % 10 if (i // 10) % 2 == 0 else 9 - i % 10), 5.7 - 0.52 * (i // 10)) for i in range(100)]
    c.path(spots, color=GREY, width=1.2)
    for p, k in zip(spots, order):
        ink = NITROGEN if k < many else GREY
        c.circle(p, 0.19, color=ink, width=1.0, fill=tint(ink, 0.2) if k < many else "#ffffff")
    assert sum(k < many for k in order) == many
    words(c, 7.5, 5.7, "the nitrogen of a protein, as 100 dots", pos="right", colour="mutedtext")
    c.circle((7.7, 4.6), 0.19, color=NITROGEN, width=1.0, fill=tint(NITROGEN, 0.2))
    words(c, 8.1, 4.6, "48 went over iron in a works", pos="right", colour=NITROGEN)
    c.circle((7.7, 3.8), 0.19, color=GREY, width=1.0, fill="#ffffff")
    words(c, 8.1, 3.8, ["52 came the old ways:"], pos="right")
    words(c, 8.1, 3.35, "bacteria, lightning, saltpetre", pos="right")
    words(c, 7.5, 2.2, ["a mean for the world in 2020,", "not a measurement of you"], pos="right", colour="mutedtext")
    says(c, 13.3, 0.4, "model for the world, not a count")
