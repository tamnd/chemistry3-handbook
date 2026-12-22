"""F2, Chapter 4, fig:wei-problem-four-scales. Problem: four scales to read. The values are here and in the solutions."""

from _f2_04 import WATER, tint

from chb.figlib import FULL, figure

# what it is, value of the water, first and last mark of the piece, step, every so many marks a number, runs down
FOUR = [("cylinder", 142.6, 130, 150, 2, 5, False), ("pipette", 6.37, 6.0, 7.0, 0.1, 5, True), ("burette", 20.05, 19.5, 20.5, 0.1, 5, True),
        ("jug", 215, 100, 300, 50, 2, False)]


@figure("f2-04-problem-four-scales", size=(FULL, 2.3), panels=4, cols=4, kind="apparatus",
        alt="Four pieces of scales with water. A is a measuring cylinder with numbers at 130, 140 and 150 millilitres and four lines between two numbers. B is a pipette "
            "with a scale from 6 to 7 millilitres that runs downward, and C a burette from 19.5 to 20.5, both with ten divisions for a millilitre. D is a jug with lines "
            "at 100, 150, 200, 250 and 300 millilitres. The values are in the solutions.")
def four(cs):
    for c, (kind, value, first, last, step, every, down) in zip(cs, FOUR, strict=True):
        c.view(-3.9, 3.0, -0.6, 8.2)

        def y(v, first=first, last=last, down=down):
            t = (v - first) / (last - first)
            return 7.6 * (1 - t if down else t)
        R, rise = {"cylinder": (1.7, 0.75), "pipette": (1.0, 0.5), "burette": (1.3, 0.7), "jug": (2.4, 0.0)}[kind]
        top = [(x, y(value) + rise * (abs(x) / R) ** 3) for x in [R * (2 * i / 30 - 1) for i in range(31)]]
        c.path([(-R, -0.5), *top, (R, -0.5)], closed=True, color=None, fill=tint(WATER, 0.74))
        c.path(top, color=WATER, width=1.2)
        for x in (-R, R):
            c.segment((x, -0.5), (x, 8.1), width=1.0)
        n = round((last - first) / step)
        for i in range(n + 1):
            v = first + i * step
            long = abs(v / (step * every) - round(v / (step * every))) < 1e-9
            c.segment((-R, y(v)), (-R + (0.75 if long else 0.42) * min(R, 1.5), y(v)), width=0.8)
            if long:
                c.text((-R, y(v)), f"{v:g}", pos="left", gap=3)
        c.caption = kind
