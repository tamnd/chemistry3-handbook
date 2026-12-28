"""T4, Chapter 7: what the soda ash of the United States was used for in 2024."""

from _t4_07 import bars, graph, MASS, page, SALT_INK, SODA_INK, words

from chb.figlib import FULL, figure

H = 2.5


@figure("t4-07-uses-of-soda-ash", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eight lying bars in percent: glass 45, chemicals 29, other uses 9, dealers 7, soap and detergents 5, cleaning of flue gas 3, paper 1, water 1.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 50), (0, 8), (4.4, 1.2, 12.6, 5.8), (0, 10, 20, 30, 40, 50), (), "percent of the soda ash that was sold in the country", down=0.75)
    for k, (name, share) in enumerate((("glass", 45), ("chemicals", 29), ("other uses", 9), ("dealers", 7), ("soap and detergents", 5), ("cleaning of flue gas", 3), ("paper", 1), ("water", 1))):
        bars(c, f, 0, share, 7.2 - k, 7.8 - k, SODA_INK if k == 0 else SALT_INK, 0.55)
        words(c, 4.2, f(0, 7.5 - k)[1], name, pos="left")
        words(c, f(share, 0)[0] + 0.12, f(0, 7.5 - k)[1], str(share), pos="right")
