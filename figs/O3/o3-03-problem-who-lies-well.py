"""O3, Chapter 3: problem who lies well."""

from _o3_03_draw import FULL, page, drop, EMPTY_INK, end, FULL_INK, np, way, words, figure


@figure("o3-03-problem-who-lies-well", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Four drawings of a molecule from the end. A: a blue C-H bond in front, an orange C-H bond at the back, 180 "
            "degrees apart. B: a blue lone pair at the back, an orange C-H bond in front, 180 degrees apart. C: a blue and an "
            "orange C-H bond 67 degrees apart. D: a blue lone pair and an orange C-F bond, 180 degrees apart.")
def problem_who_lies_well(c):
    page(c, FULL, 2.1)
    pale = {(s, j): "#B8BDC6" for s in "fb" for j in range(3)}
    for k, name in enumerate("ABCD"):
        x, y = 1.75 + 3.37 * k, 3.05
        ink = dict(pale)
        if name in "AC":
            i, turn = (1, 60) if name == "A" else (0, 67)
            ink["f", 0], ink["b", i] = FULL_INK, EMPTY_INK
            end(c, x, y, turn, inks=ink, thick={("f", 0): 2.6, ("b", i): 2.6}, r=0.5, reach=1.25)
        else:
            ink["f", 0] = EMPTY_INK
            drop(c, np.array([x, y]) + 0.5 * way(180), 180, 1.15, 0.36, FULL_INK, layer=1)
            end(c, x, y, 180, front=("H" if name == "B" else "F", "H", "H"), back=(None, "H", "H"), inks=ink, thick={("f", 0): 2.6}, r=0.5, reach=1.25)
        words(c, x, 0.8, {"A": "180°", "B": "lone pair, 180°", "C": "67°", "D": "lone pair, 180°"}[name], "mutedtext")
        words(c, x, 0.32, name)
