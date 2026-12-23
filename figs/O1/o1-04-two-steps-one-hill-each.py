"""O1, Chapter 4, fig:psh-two-hills. A mechanism of two steps as two hills."""

from _o1_04 import page, words

from chb.figlib import FULL, figure, reactions

H = 2.7


@figure("o1-04-two-steps-one-hill-each", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="A curve of the energy that goes up to a first hill, down into a valley, up to a second hill and down to the end. "
            "The hills are marked: the arrows of step 1, the arrows of step 2. The valley between them is marked: between.")
def two_steps_one_hill_each(c):
    page(c, FULL, H)
    f = reactions.profile(c, [50, 112, 82, 100, 40], height=4.4, step=2.6, low=22, high=118, xs=[1.6, 4.2, 6.7, 9.0, 11.6])
    for i, t in ((1, "the arrows of step 1"), (3, "the arrows of step 2")):
        p = f.at(i)
        words(c, p[0], p[1] + 0.35, t, "accent")
    for i, t in ((0, "before"), (2, "between"), (4, "after")):
        p = f.at(i)
        words(c, p[0], p[1] - 0.35, t)
