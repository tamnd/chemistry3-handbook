"""O3, Chapter 3: clouds of two bonds."""

from _o3_03_draw import FULL, page, BEHIND, drop, FRONT, FULL_INK, model, np, words, figure


@figure("o3-03-clouds-of-two-bonds", size=(FULL, 2.5), aspect="auto", kind="orbital",
        alt="Two views from the end, a model. Left, on top: the three blue clouds of the front bonds cover the three grey "
            "clouds of the back bonds. Right, the gap form: each grey cloud lies between two blue ones.")
def clouds_of_two_bonds(c):
    page(c, FULL, 2.5)
    for x, turn, name in ((3.5, 11, "on top: cloud before cloud"), (10.1, 60, "gap form: cloud between clouds")):
        o = np.array([x, 3.15])
        for k in range(3):
            drop(c, o, turn + 120 * k, 2.1, 0.62, BEHIND, k=0.6, layer=1)
        for k in range(3):
            drop(c, o, 120 * k, 2.1, 0.62, FULL_INK, k=0.6, layer=3)
        c.circle(o, 0.09, fill=FRONT, color=FRONT, layer=5)
        words(c, x, 0.45, name)
    words(c, 6.8, 5.6, "front bonds", FULL_INK)
    words(c, 6.8, 5.15, "back bonds", BEHIND)
    model(c, 13.35, 6.05)
