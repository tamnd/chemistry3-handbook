"""O3, Chapter 3: check shape from loan."""

from _o3_03_draw import FULL, page, drop, end, FULL_INK, np, way, words, figure


@figure("o3-03-check-shape-from-loan", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Three drawings of methylamine from the end, A to C, with the nitrogen atom at the back. In front stand the "
            "hydrogen atoms 1 at the top, 2 at the lower right and 3 at the lower left. The lone pair is a cloud: in A it "
            "stands behind hydrogen 1, in B it points straight down, and in C to the upper right.")
def check_shape_from_loan(c):
    page(c, FULL, 2.2)
    for k, (name, turn) in enumerate((("A", 20), ("B", 180), ("C", 60))):
        x, y = 2.4 + 4.4 * k, 3.2
        drop(c, np.array([x, y]) + 0.5 * way(turn), turn, 1.35, 0.42, FULL_INK, layer=1)
        end(c, x, y, turn, front=("" if name == "A" else "$\\mathrm{H_1}$", "$\\mathrm{H_2}$", "$\\mathrm{H_3}$"), back=(None, "H", "H"), r=0.5, reach=1.35, off=0)
        if name == "A":
            words(c, x - 0.42, y + 1.3, "$\\mathrm{H_1}$")
        words(c, x, 0.4, name)
