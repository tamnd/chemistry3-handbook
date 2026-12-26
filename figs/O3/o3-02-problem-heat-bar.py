"""O3, Chapter 2: problem heat bar."""

from _o3_02_draw import FULL, page, axes, bar, GREY, words, figure


@figure("o3-02-problem-heat-bar", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four bars with the letters A, B, C and D for the heat from burning one mole of four gases with the formula "
            "C6H14: 4184.1, 4194.7, 4176.3 and 4187.6 kilojoules. The axis begins at 4170.")
def problem_heat_bar(c):
    page(c, FULL, 2.6)
    at = axes(c, (2.6, 11.4, 1.2, 5.75), (0, 4), (4170, 4200), [], [4170, 4180, 4190, 4200], "", "heat from one mole, kJ")
    for k, (n, v) in enumerate((("A", -177.8), ("B", -167.2), ("C", -185.6), ("D", -174.3))):
        q = 6 * 393.51 + 7 * 285.83 + v
        x0, y0 = at(k + 0.22, 4170)
        x1, y1 = at(k + 0.78, q)
        bar(c, x0, x1, y0, y1, GREY, f"{q:.1f}")
        words(c, (x0 + x1) / 2, 0.8, r"\textbf{" + n + "}")
    c.path([(2.45, 1.32), (2.75, 1.42), (2.45, 1.52), (2.75, 1.62)], color="ink", width=0.9)
