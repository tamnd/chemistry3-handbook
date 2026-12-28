"""T4, Chapter 8: the reserve as printed in four years, and what was dug between"""

from _t4_08 import bars, graph, GREY, page, PHOSPHATE_INK, says, SHEETS, words, WRONG

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-08-reserves-went-up", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars for the reserve of phosphate rock in billion tonnes: sheet of 2000: 12, 2020: 69, 2022: 71, 2025: 74. At the right a thin bar: 4.7, all rock that was dug between the first sheet and the last.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 6), (0, 80), (1.5, 1.4, 12.6, 5.9), (), (0, 20, 40, 60, 80), "", "billion tonnes of rock")
    for k, (sheet, much) in enumerate(((2000, 12), (2020, 69), (2022, 71), (2025, 74))):
        bars(c, f, k + 0.2, k + 0.8, 0, much, PHOSPHATE_INK)
        words(c, f(k + 0.5, 0)[0], f(0, much)[1] + 0.25, f"{much}")
        words(c, f(k + 0.5, 0)[0], 1.05, f"sheet of {sheet}")
    years = sorted(SHEETS.values())
    dug = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(years, years[1:])) / 1000
    assert round(dug, 1) == 4.7
    bars(c, f, 4.95, 5.55, 0, dug, WRONG)
    words(c, f(5.25, 0)[0], f(0, dug)[1] + 0.25, f"{dug:.1f}")
    words(c, f(5.25, 0)[0], 1.05, "dug since then", colour=WRONG)
    says(c, 13.3, 0.35, "measured by an office; the last bar is our sum")
