"""P8, Chapter 10, fig:stl-area. The area of one gram against the size of its grains."""

from _p8_10 import GRAIN, QUARTZ, STRUT, WATER, Paper, dot, grains, page, says, words

from chb.figlib import figure


@figure("p8-10-area-in-a-gram-of-grains", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="Two falling straight lines on paper with steps of ten. The area of one gram goes from about 2000 square metres at 1 nm to 0.002 at 1 mm for quartz. The line for water lies a little higher. Marks stand at 2.3 square metres for 1 µm and 226 for 10 nm.")
def area_in_a_gram_of_grains(c):
    page(c, 5.3, 3.1)
    p = Paper(c, (1.7, 12.9), (1.5, 6.9), (1e-9, 1e-3), (1e-3, 1e4), xlog=True, ylog=True)
    p.bottom([10 ** k for k in range(-9, -2)], "diameter", ["1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm"], grid=True)
    p.left([1e-3, 1e-2, 0.1, 1, 10, 100, 1000], "area of one gram, m²", ["0.001", "0.01", "0.1", "1", "10", "100", "1000"], grid=True)
    p.curve(lambda d: 6 / (1000 * d) / 1000, 1e-9, 1e-3, color=WATER, width=1.8, dash="dashed")
    p.curve(lambda d: 6 / (QUARTZ * d) / 1000, 1e-9, 1e-3, color=GRAIN, width=2.0)
    for d, n in ((1e-8, "226 m²"), (1e-6, "2.3 m²")):
        q = p.at(d, 6 / (QUARTZ * d) / 1000)
        dot(c, q, "square", GRAIN)
        c.text((q[0] - 0.2, q[1] - 0.28), STRUT + n, pos="left", gap=0)
    words(c, 9.4, 4.75, "drops of water", colour=WATER)
    words(c, 8.0, 2.75, "grains of quartz", colour=GRAIN)
    says(c, 13.2, 7.55, "computed for balls of one size")
