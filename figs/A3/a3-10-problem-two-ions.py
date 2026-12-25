"""A3, Chapter 10: problem two ions."""

from _a3_10 import ANALYTE, INK, Graph, hill, many, page, words
from chb.figlib import FULL, figure


@figure("a3-10-problem-two-ions", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="One hill with its top at 131.1065. An arrow at half of its height shows its width, from 131.041 to 131.172. Three "
            "marks below the axis stand at 131.0703, 131.1067 and 131.1430.")
def problem_two_ions(c):
    page(c, FULL, 2.7)
    g = Graph(c, (130.95, 131.27), (0, 1.15), (1.0, 2.2, 11.8, 4.0), [(130.95 + 0.05 * k, f"{130.95 + 0.05 * k:.2f}") for k in range(7)], [], "", "signal")
    for k in range(33):
        x = g(130.95 + 0.01 * k, 0)[0]
        c.segment((x, 2.2), (x, 2.27), color=INK, width=0.5)
    c.path([g(*p) for p in many(lambda m: hill(m, 131.1065, 0.131), 130.95, 131.27)], color=ANALYTE, width=1.8)
    c.arrow(g(131.041, 0.5), g(131.172, 0.5), color=INK, width=1.0, both=True)
    words(c, g(131.1065, 0)[0], g(0, 0.5)[1] + 0.25, "half of the height", "mutedtext")
    for m, f in ((131.0703, r"$\mathrm{C_6H_{11}O_3^+}$"), (131.1067, r"$\mathrm{C_7H_{15}O_2^+}$"), (131.1430, r"$\mathrm{C_8H_{19}O^+}$")):
        x = g(m, 0)[0]
        c.arrow((x, 1.05), (x, 1.6), color=INK, width=1.0)
        words(c, x + 0.05, 0.75, f)
    words(c, 12.8, 1.35, "$m/z$", pos="left")
    words(c, 0.2, 0.3, "model", "mutedtext", "right")
