"""F3, Chapter 9, fig:fit-problem-five-cups. One cup on one scale with 5 to 25 mL of a clear liquid; the numbers are made up."""

from _f3_09 import READ, fit, near, tint

from chb.figlib import FULL, figure

V, M = [5, 10, 15, 20, 25], [34.6, 38.5, 42.6, 46.4, 50.4]
F = fit(V, M)
assert near(F.b, 0.790, 9) and near(F.a, 30.65, 9) and near(F.u, 0.071, 3) and near(F.ub, 0.0045, 4) and near(F.ua, 0.07, 2)
assert [round(d, 9) for d in F.d] == [0, -0.05, 0.1, -0.05, 0]


@figure("f3-09-problem-five-cups", size=(FULL, 1.9), kind="drawing",
        alt="Five drawings of the same cup on a scale. With 5 millilitres of liquid the display shows 34.6 grams, with 10 it shows 38.5, "
            "with 15 it shows 42.6, with 20 it shows 46.4 and with 25 it shows 50.4.")
def five_cups(c):
    for i, (v, m) in enumerate(zip(V, M, strict=True)):
        x = 3.15 * i
        c.polygon([(x - 1.25, 0), (x + 1.25, 0), (x + 1.25, 0.85), (x - 1.25, 0.85)], fill=tint("muted", 0.8), width=0.9)
        c.polygon([(x - 0.72, 0.17), (x + 0.72, 0.17), (x + 0.72, 0.68), (x - 0.72, 0.68)], fill="white", width=0.6)
        c.text((x, 0.425), f"{m:.1f} g", pos="center", size="footnotesize")
        c.segment((x - 1.05, 0.95), (x + 1.05, 0.95), width=1.8)
        c.polygon([(x - 0.7, 1.02), (x + 0.7, 1.02), (x + 0.7, 1.02 + 0.075 * v), (x - 0.7, 1.02 + 0.075 * v)], fill=tint(READ, 0.6), color=None)
        c.path([(x - 0.7, 3.35), (x - 0.7, 1.0), (x + 0.7, 1.0), (x + 0.7, 3.35)], width=1.1)
        c.text((x, 3.5), f"{v} mL", pos="above", gap=1)
