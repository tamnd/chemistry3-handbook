"""Q1, Chapter 12, fig:huc-data-lab-steps. The five heats of hydrogenation beside the heats of separate double bonds."""

from _q1_12 import FULL, GAIN, GREY, bar, frame, lines, page

from chb.figlib import figure

HF = {"benzene": 82.9, "cyclohexadiene": 104.58, "cyclohexene": -4.32, "cyclohexane": -123.1, "butadiene": 108.8, "1-butene": -0.63, "butane": -127.1}
STEPS = (("cyclohexene", "cyclohexane", "cyclohexene", 1, 118.8), ("cyclohexadiene", "cyclohexane", "cyclohexene", 2, 227.7), ("benzene", "cyclohexane", "cyclohexene", 3, 206.0),
         ("1-butene", "butane", "1-butene", 1, 126.5), ("butadiene", "butane", "1-butene", 2, 235.9))
GAINS = {"cyclohexadiene": 9.9, "benzene": 150.3, "butadiene": 17.0}


@figure("q1-12-data-lab-steps", size=(FULL, 3.1), kind="graph",
        alt="Five pairs of columns in kilojoules per mole. Cyclohexene 118.8; cyclohexadiene 227.7 against 237.6; benzene 206.0 against 356.3; 1-butene 126.5; butadiene 235.9 against 252.9. The gaps "
            "are 9.9 for cyclohexadiene, 150.3 for benzene and 17.0 for butadiene.")
def steps(c):
    page(c, FULL, 3.1)
    f = frame(c, (0, 5), (0, 390), (1.35, 1.15, 13.0, 7.0))
    f.axes("", "q", "", r"\mathrm{kJ/mol}", xticks=(), yticks=(0, 100, 200, 300))
    for i, (name, end, one, n, heat) in enumerate(STEPS):
        got, full = HF[name] - HF[end], n * (HF[one] - HF[end])
        assert abs(got - heat) < 0.06
        (a, y), (b, _) = f(i + 0.14, 0), f(i + 0.5, 0)
        top, high = f(0, got)[1], f(0, full)[1]
        bar(c, a, y, b, top, GREY, k=0.45)
        c.label(((a + b) / 2, top), f"{heat:.1f}", pos="above", gap=2, size="footnotesize", tick=True)
        if n > 1:
            e = f(i + 0.86, 0)[0]
            bar(c, b, y, e, high, GAIN, k=0.85, dash="dashed")
            for k in range(1, n):
                c.segment((b, y + (high - y) * k / n), (e, y + (high - y) * k / n), color=GAIN, width=0.7, dash="dashed")
            assert round(full - got, 1) == GAINS[name]
            c.label(((b + e) / 2, high), f"{full - got:.1f}", pos="above", gap=2, size="footnotesize", tick=True, color=GAIN)
        lines(c, f(i + 0.5, 0)[0], 0.75, name, size="footnotesize")
