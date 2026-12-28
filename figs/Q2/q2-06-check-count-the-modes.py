"""Q2, Chapter 6, fig:ens-check-count. Check question: how many waves has each molecule."""

from _q2_06 import FULL, figure, page, solid, table

H = 2.35


@figure("q2-06-check-count-the-modes", size=(FULL, H), kind="drawing",
        alt="A table of five molecules with their pictures. Carbon monoxide has 2 atoms, carbon dioxide 3, water 3, ammonia 4 and butane 14. The columns for "
            "the shape, on one line or not, and for the number of waves are empty.")
def f(c):
    page(c, H)
    names = [("carbon-monoxide", "carbon monoxide, CO", 2), ("carbon-dioxide", r"carbon dioxide, CO$_2$", 3), ("water", r"water, H$_2$O", 3),
             ("ammonia", r"ammonia, NH$_3$", 4), ("butane", r"butane, C$_4$H$_{10}$", 14)]
    _, y1, _ = table(c, 0.2, 5.75, (4.6, 2.9, 1.6, 2.2, 1.8), ("", "", "atoms", "on a line?", "waves"),
                     [("", s, str(n), "....", "....") for _, s, n in names], height=0.92, left=2)
    for i, (name, _, _) in enumerate(names):
        solid(c, name, 2.2, y1 - 0.92 * (i + 0.5), scale=0.25 if name == "butane" else 0.34, turn=20 if name != "butane" else 8, tilt=-62 if name == "ammonia" else 18)
