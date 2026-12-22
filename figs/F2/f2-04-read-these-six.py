"""F2, Chapter 4, fig:wei-six-scales. Check: six scales with water. The values are in the program and in the answers."""

from _f2_04 import WATER, tint

from chb.figlib import FULL, figure

# kind, value of the water, first and last mark of the piece, step, every so many marks a number, runs down
SIX = [("cylinder", 43.5, 38, 48, 1, 5, False), ("cylinder", 16.8, 14, 19, 0.5, 2, False), ("cylinder", 7.34, 6.6, 8.2, 0.2, 5, False),
       ("burette", 12.47, 12.0, 13.0, 0.1, 5, True), ("burette", 0.85, 0.4, 1.4, 0.1, 5, True), ("jug", 330, 200, 450, 50, 2, False)]


@figure("f2-04-read-these-six", size=(FULL, 3.6), panels=6, cols=3, kind="apparatus",
        alt="Six pieces of scales with water. A, B and C are measuring cylinders with steps of 1, 0.5 and 0.2 millilitres. D and E are burettes with "
            "steps of 0.1 millilitre, numbered from above. F is a jug with steps of 50 millilitres. The values are in the solutions.")
def six(cs):
    for c, (kind, value, first, last, step, every, down) in zip(cs, SIX, strict=True):
        c.view(-4.4, 4.0, -0.6, 8.2)

        def y(v, first=first, last=last, down=down):
            t = (v - first) / (last - first)
            return 7.6 * (1 - t if down else t)
        rise = 0.0 if kind == "jug" else 0.75
        R = 2.6 if kind == "jug" else 1.5
        top = [(x, y(value) + rise * (abs(x) / R) ** 3) for x in [R * (2 * i / 30 - 1) for i in range(31)]]
        c.path([(-R, -0.5), *top, (R, -0.5)], closed=True, color=None, fill=tint(WATER, 0.74))
        c.path(top, color=WATER, width=1.2)
        for x in (-R, R):
            c.segment((x, -0.5), (x, 8.1), width=1.0)
        n = round((last - first) / step)
        for i in range(n + 1):
            v = first + i * step
            long = abs(v / (step * every) - round(v / (step * every))) < 1e-9
            c.segment((-R, y(v)), (-R + (1.1 if long else 0.6), y(v)), width=0.8)
            if long:
                c.text((-R, y(v)), f"{v:g}", pos="left", gap=3)
        c.caption = ""
