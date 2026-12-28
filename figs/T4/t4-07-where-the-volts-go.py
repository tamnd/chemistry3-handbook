"""T4, Chapter 7: three parts of the voltage of two cells."""

from _t4_07 import bars, ENERGY, graph, MARK, MASS, page, SALT_INK, says, words

from chb.figlib import FULL, figure

H = 2.3


@figure("t4-07-where-the-volts-go", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two lying bars in volts. A cell with a membrane at 3.5 kiloamperes for each square metre: 2.19 the climb, 0.37 the metal, 0.52 everything else, together 3.08. A cell with a diaphragm at 2.32: 2.19, 0.25, 1.13, together 3.57.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 4), (0, 2), (2.9, 1.35, 12.3, 4.2), (0, 1, 2, 3, 4), (), "volts")
    c.segment(f(0, 0), f(0, 2), color="ink", width=0.8)
    for y, name, j, parts in ((1.5, "membrane", "3.5", (2.19, 0.37, 0.52)), (0.5, "diaphragm", "2.32", (2.19, 0.25, 1.13))):
        low = 0
        for part, ink in zip(parts, (SALT_INK, MASS, ENERGY)):
            bars(c, f, low, low + part, y - 0.27, y + 0.27, ink, 0.65)
            words(c, *f(low + part / 2, y), (r"\footnotesize " if part < 0.3 else "") + f"{part:.2f}")
            low += part
        words(c, f(low, y)[0] + 0.15, f(low, y)[1], f"{low:.2f} V", pos="right")
        words(c, 1.45, f(0, y)[1], [name, j + r" kA/m\textsuperscript{2}"])
    for x, text, ink in ((3.2, "the least that nature asks for", SALT_INK), (8.1, "metal", MASS), (9.8, "electrodes, water, wall", ENERGY)):
        c.circle((x, 5.2), 0.13, fill=ink, color=ink)
        words(c, x + 0.25, 5.2, text, pos="right")
    says(c, 13.3, 0.35, "computed")
