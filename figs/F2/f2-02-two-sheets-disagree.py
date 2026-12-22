"""F2, Chapter 2, fig:lbl-two-sheets-disagree. Flash points of five liquids, each from several records of one PubChem page, read 2026-12-23."""

from chb.figlib import FULL, figure


def f(x):
    return (x - 32) / 1.8


CLOSED = {"acetone": [f(0), -18, -16.99, f(-4)], "ethyl acetate": [f(24), 7.2, -4], "ethanol": [f(55), 14.0, 12.0], "acetic acid": [f(103), f(104), 39],
          "glycerol": [f(320), 176]}
OPEN = {"acetic acid": [f(112)], "glycerol": [177]}


@figure("f2-02-two-sheets-disagree", size=(FULL, 2.2), kind="graph",
        alt="Five rows of points on one line of temperature from \u221240 to 200 °C. Acetone between \u221220 and \u221217. Ethyl acetate twice near "
            "\u22124 and once at 7. Ethanol between 12 and 14. Acetic acid at 39 and 40, and 44 in the open cup. Glycerol at 160 and 176, and 177 in "
            "the open cup.")
def disagree(c):
    c.view(0, 13.4, 0, 5.55)
    x0, x1 = 3.0, 12.5

    def x(t):
        return x0 + (t + 40) / 240 * (x1 - x0)
    for t in range(-40, 201, 20):
        c.segment((x(t), 0.75), (x(t), 5.35), color="light", width=0.5)
        if t % 40 == 0:
            c.text((x(t), 0.45), f"\u2212{-t}" if t < 0 else str(t), size="small", gap=0)
    c.segment((x0, 0.75), (x1, 0.75), width=0.8)
    c.text((x1 + 0.62, 0.45), "°C", size="small", gap=0)
    for i, name in enumerate(CLOSED):
        y = 4.9 - 0.88 * i
        c.text((0.1, y), name, pos="right", gap=0)
        vals = CLOSED[name] + OPEN.get(name, [])
        c.segment((x(min(vals)), y), (x(max(vals)), y), color="muted", width=1.0)
        for t in CLOSED[name]:
            c.circle((x(t), y), 0.13, fill="accent", color="white", width=0.4)
        for t in OPEN.get(name, []):
            c.circle((x(t), y), 0.13, fill="white", color="accent", width=1.2)
        d = max(vals) - min(vals)
        c.text((x(max(vals)) + 0.35, y), f"{d:.0f} degrees apart", pos="right", size="footnotesize", color="muted", gap=0)
