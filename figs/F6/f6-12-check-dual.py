"""F6, Chapter 12, fig:brd-check-dual. Five things and three empty columns."""

from _f6_12 import FULL, figure, grid, page


@figure("f6-12-check-dual", size=(0.9 * FULL, 1.55), aspect="auto", kind="drawing",
        alt="An empty table. Its lines are a loaf of bread, a railway, a translator, saltpetre and an oven. Its columns are: in peace, in war, who decides?")
def dual(c):
    page(c, 0.9 * FULL, 1.55)
    grid(c, (0.05, 3.1, 6.1, 9.1, 12.05), 3.85, 0.62, [["a thing", "in peace", "in war", "who decides?"], *[[t, "", "", ""] for t in ("a loaf of bread", "a railway", "a translator", "saltpetre", "an oven")]])
