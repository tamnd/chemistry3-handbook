"""E4, Chapter 3: from percent to seats. All numbers are computed here from the invented lists of the chapter with the molar masses of the text."""

from _e4_gst import BAD, FULL, GREY, INK, MOLAR, OLIVINE, PALE, Plot, bold, figure, page, rect, seats, tint, words

GOOD = {"SiO2": 40.9, "MgO": 49.4, "FeO": 9.8}
NAME = {"SiO2": "SiO$_2$", "MgO": "MgO", "FeO": "FeO", "Al2O3": "Al$_2$O$_3$", "CaO": "CaO", "Na2O": "Na$_2$O"}


@figure("e4-03-percent-to-seats", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table with the columns oxide, percent, moles, oxygens and seats. SiO2: 40.9, 0.6808, 1.3615, 1.000 silicon. MgO: 49.4, 1.2258, 1.2258, 1.800 magnesium. FeO: 9.8, 0.1364, 0.1364, 0.200 iron. Sums: 100.1 percent, 2.7237 oxygens, 3.000 seats.")
def percent_to_seats(c):
    """E4, Chapter 3, fig:gst-percent-to-seats."""
    page(c, FULL, 1.95)
    columns = (0.6, 4.2, 6.9, 9.6, 12.8)
    for x, head, pos in zip(columns, ("oxide", "percent", "moles", "oxygens", "seats"), ("right", "left", "left", "left", "left"), strict=True):
        words(c, x, 4.5, head, pos=pos, color=GREY)
    c.segment((0.4, 4.15), (13.0, 4.15), color=INK, width=0.9)
    got = seats(GOOD, 4)
    oxygen = 0.0
    for k, (o, p) in enumerate(GOOD.items()):
        y = 3.65 - 0.75 * k
        n = p / MOLAR[o][0]
        oxygen += n * MOLAR[o][2]
        words(c, columns[0], y, NAME[o], pos="right")
        for x, text in zip(columns[1:], (f"{p:.1f}", f"{n:.4f}", f"{n * MOLAR[o][2]:.4f}", f"{got[o]:.3f} {o[:2]}"), strict=True):
            words(c, x, y, text, pos="left")
    c.segment((0.4, 1.75), (13.0, 1.75), color=INK, width=0.6)
    for x, text in ((columns[1], f"{sum(GOOD.values()):.1f}"), (columns[3], f"{oxygen:.4f}"), (columns[4], f"{sum(got.values()):.3f}")):
        words(c, x, 1.35, rf"\textbf{{{text}}}", pos="left")
    words(c, columns[0], 1.35, "sum", pos="right")
    words(c, columns[3], 0.55, rf"4 / {oxygen:.4f} = {4 / oxygen:.4f}, the factor", pos="left", color=GREY)
    words(c, columns[4], 0.55, "must be 3", pos="left", color=GREY)
    assert f"{oxygen:.4f} {4 / oxygen:.4f} {sum(got.values()):.3f}" == "2.7237 1.4686 3.000"


@figure("e4-03-sum-of-the-seats", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Three bars for the sum of the seats on an axis from 2.90 to 3.02. The good list gives 3.000, the list with silicon dioxide one percent too high 2.995, and the list with two digits swapped 2.958. An upright line stands at 3.")
def sum_of_the_seats(c):
    """E4, Chapter 3, fig:gst-sum."""
    page(c, FULL, 2.0)
    lists = (("the good list", GOOD), ("SiO$_2$ one percent higher", {**GOOD, "SiO2": 41.3}), ("two digits swapped", {**GOOD, "MgO": 44.9}))
    p = Plot(c, (4.9, 1.15, 12.6, 4.7), (2.90, 3.02), (0, 3))
    values = []
    for k, (name, analysis) in enumerate(lists):
        v = sum(seats(analysis, 4).values())
        values.append(round(v, 3))
        y0, y1 = p.at(2.9, 2.75 - k)[1], p.at(2.9, 2.25 - k)[1]
        rect(c, 4.9, y1, p.at(v, 0)[0], y0, color=INK, fill=tint(BAD if v < 2.99 else OLIVINE, 0.45), width=0.9)
        words(c, 4.7, (y0 + y1) / 2, name, pos="left")
        words(c, p.at(v, 0)[0] - 0.15, (y0 + y1) / 2, f"{v:.3f}", pos="left")
    assert values == [3.0, 2.995, 2.958]
    p.axes((2.90, 2.92, 2.94, 2.96, 2.98, 3.00), (), "seats for four oxygens", fx="{:.2f}")
    p.upright(3.0, color=INK)
    words(c, p.at(3.0, 0)[0] + 0.12, 4.55, "3", pos="right")


@figure("e4-03-check-which-analysis", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table of four analyses. A, olivine: 39.8 SiO2, 45.1 MgO, 15.1 FeO, total 100.0, sum 3.002. B, olivine: 43.0, 44.0, 12.8, total 99.8, sum 2.940. C, plagioclase: 60.2 SiO2, 23.2 Al2O3, 5.1 CaO, 8.4 Na2O, total 96.9, sum 4.996. D, plagioclase: 55.6, 28.3, 5.7, 10.4, total 100.0, sum 5.196.")
def which_analysis(c):
    """E4, Chapter 3, fig:gst-which-analysis."""
    page(c, FULL, 1.95)
    rows = (("A", "olivine", 4, {"SiO2": 39.8, "MgO": 45.1, "FeO": 15.1}, 3.002), ("B", "olivine", 4, {"SiO2": 43.0, "MgO": 44.0, "FeO": 12.8}, 2.940),
            ("C", "plagioclase", 8, {"SiO2": 60.2, "Al2O3": 23.2, "CaO": 5.1, "Na2O": 8.4}, 4.996), ("D", "plagioclase", 8, {"SiO2": 55.6, "Al2O3": 28.3, "CaO": 5.7, "Na2O": 10.4}, 5.196))
    for x, head, pos in ((1.2, "called", "right"), (3.6, "percent by mass", "right"), (11.2, "total", "left"), (13.0, "seats", "left")):
        words(c, x, 4.5, head, pos=pos, color=GREY)
    c.segment((0.3, 4.15), (13.16, 4.15), color=INK, width=0.9)
    for k, (letter, name, oxygens, analysis, want) in enumerate(rows):
        y = 3.6 - 0.92 * k
        bold(c, 0.6, y, letter)
        words(c, 1.2, y, name, pos="right")
        for j, (o, p) in enumerate(analysis.items()):
            words(c, 3.6 + 1.66 * j, y + 0.2, NAME[o], pos="right", color=GREY)
            words(c, 3.6 + 1.66 * j, y - 0.2, f"{p:.1f}", pos="right")
        v = sum(seats(analysis, oxygens).values())
        assert abs(v - want) < 0.0006, (letter, v)
        words(c, 11.2, y, f"{sum(analysis.values()):.1f}", pos="left")
        words(c, 13.0, y, f"{v:.3f}", pos="left")
        c.segment((0.3, y - 0.46), (13.16, y - 0.46), color=PALE if k < 3 else INK, width=0.6 if k < 3 else 0.9)
