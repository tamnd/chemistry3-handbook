"""Q1, Chapter 12, fig:huc-heats-of-six. Heats of hydrogenation from the heats of formation of data/Q1/heats-of-hydrogenation."""

from _q1_12 import FULL, GAIN, GREY, STRUT, bar, page

from chb.figlib import figure

HF = {"benzene": 82.9, "cyclohexene": -4.32, "cyclohexane": -123.1, "butadiene": 108.8, "1-butene": -0.63, "butane": -127.1}
ROWS = (("1-butene", "butane", "1-butene", 1), ("butadiene", "butane", "1-butene", 2), ("cyclohexene", "cyclohexane", "cyclohexene", 1), ("benzene", "cyclohexane", "cyclohexene", 3))
HEATS = {"1-butene": 126.5, "butadiene": 235.9, "cyclohexene": 118.8, "benzene": 206.0}


@figure("q1-12-heats-of-six", size=(FULL, 2.85), kind="graph",
        alt="Four horizontal bars for the heat of hydrogenation in kilojoules per mole. 1-butene 126.5; butadiene 235.9 with a small pale part of 17.0 up to twice 126.5; cyclohexene "
            "118.8; benzene 206.0 with a large pale part of 150.3 up to three times 118.8.")
def heats(c):
    page(c, FULL, 2.85)
    x0, s = 2.75, 10.0 / 370
    for t in range(0, 361, 60):
        c.segment((x0 + s * t, 1.25), (x0 + s * t, 6.95), color="light", width=0.6)
        c.label((x0 + s * t, 1.0), str(t), pos="center", size="footnotesize", tick=True)
    c.text((x0 + 5.0, 0.4), STRUT + "heat that comes out, in kJ/mol", size="footnotesize")
    for i, (name, end, one, n) in enumerate(ROWS):
        y = 6.2 - 1.42 * i
        heat = HF[name] - HF[end]
        full = n * (HF[one] - HF[end])
        assert abs(heat - HEATS[name]) < 0.06
        bar(c, x0, y - 0.36, x0 + s * heat, y + 0.36, GREY, k=0.45)
        for k in range(1, n):
            c.segment((x0 + s * k * full / n, y - 0.36), (x0 + s * k * full / n, y + 0.36), color="ink", width=0.8, dash="dashed")
        c.text((x0 - 0.15, y), STRUT + name, pos="left", gap=0)
        if n > 1:
            bar(c, x0 + s * heat, y - 0.36, x0 + s * full, y + 0.36, GAIN, k=0.82, dash="dashed")
            assert round(full - heat, 1) in (17.0, 150.3)
            middle = x0 + s * (heat + full) / 2
            if n == 3:
                c.label((middle, y), f"{full - heat:.1f}", pos="center", color=GAIN, tick=True)
            else:
                c.label((x0 + s * full, y), f"{full - heat:.1f}", pos="right", gap=4, color=GAIN, tick=True)
        c.label((x0 + s * min(heat, full / n) / 2, y), f"{heat:.1f}", pos="center", tick=True)
    c.segment((x0, 1.25), (x0, 6.95), color="ink", width=0.9)
