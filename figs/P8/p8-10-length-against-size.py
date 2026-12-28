"""P8, Chapter 10, fig:stl-length-against-size. The gravitational length of quartz and of gold."""

from _p8_10 import GOLD, GRAIN, RHO_W, STRUT, Paper, dot, length, page, says

from chb.figlib import figure


@figure("p8-10-length-against-size", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="On paper with steps of ten two steep straight lines fall from the upper left to the lower right: the gravitational length against the diameter. Quartz goes from 0.49 m at 10 nm to 0.49 nm at 10 µm. Gold lies about ten times lower.")
def length_against_size(c):
    page(c, 5.3, 3.2)
    p = Paper(c, (1.9, 12.9), (1.5, 7.1), (1e-8, 1e-5), (1e-11, 10), xlog=True, ylog=True)
    p.bottom([1e-8, 1e-7, 1e-6, 1e-5], "diameter", ["10 nm", "100 nm", "1 µm", "10 µm"], grid=True)
    p.left([1e-9, 1e-6, 1e-3, 1], "gravitational length", ["1 nm", "1 µm", "1 mm", "1 m"], grid=True)
    p.curve(length, 1e-8, 1e-5, color=GRAIN, width=2.2)
    p.curve(lambda d: length(d, 19300 - RHO_W), 1e-8, 1e-5, color=GOLD, width=2.0, dash="dashed")
    for d, n in ((1e-8, "0.49 m"), (1e-7, "0.49 mm"), (1e-6, "0.49 µm")):
        q = p.at(d, length(d))
        dot(c, q, "square", GRAIN)
        c.text((q[0] + 0.25, q[1] + 0.12), STRUT + n, pos="right", gap=0)
    c.text((p.at(3e-7, 1)[0] + 0.25, p.at(3e-7, length(3e-7))[1] + 0.12), STRUT + "quartz", pos="right", color=GRAIN, gap=0)
    q = p.at(6e-8, length(6e-8, 19300 - RHO_W))
    c.text((q[0] - 0.2, q[1] - 0.15), STRUT + "gold", pos="left", color=GOLD, gap=0)
    says(c, 13.2, 7.75, "computed for water at 25 °C")
