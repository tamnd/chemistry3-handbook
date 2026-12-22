"""P2, Chapter 12, fig:cor-store-and-return. 100 kWh of electricity go into hydrogen, and 37 come back."""

from _p2_12_metal import STEAM  # noqa: F401  (the numbers of the text are checked there)

from chb.figlib import BACK, FULL, figure, tint

IN, GAS = 100, 61
OUT = GAS * 0.60
assert round(OUT) == 37 and IN - GAS == 39 and GAS - round(OUT) == 24
BLUE, RED = "#2F6DB5", "#C2571A"


@figure("p2-12-store-and-return", size=(FULL, 2.4), kind="graph",
        alt="A band of 100 units of electricity goes into an electrolyser. 39 units are lost, 61 stay in the hydrogen. "
            "Then a fuel cell gives 37 units of electricity, and 24 are lost.")
def sankey(c):
    s = 0.025
    y = 0.0

    def band(x0, x1, y0, h, col, k):
        c.path([(x0, y0), (x1, y0), (x1, y0 + h), (x0, y0 + h)], closed=True, color=None, fill=tint(col, k), layer=BACK)

    def down(x, y0, h, name):
        """A band of the height h that turns down and leaves."""
        import math
        r = 0.25
        n = 14
        outer = [(x + (r + h) * math.sin(a), y0 - r + (r + h) * math.cos(a)) for a in (math.pi / 2 * i / n for i in range(n + 1))]
        inner = [(x + r * math.sin(a), y0 - r + r * math.cos(a)) for a in (math.pi / 2 * i / n for i in range(n, -1, -1))]
        c.path(outer + inner, closed=True, color=None, fill=tint(RED, 0.62), layer=BACK)
        c.arrow((x + r + h / 2, y0 - r), (x + r + h / 2, y0 - r - 0.55), color=RED, width=1.0)
        c.text((x + r + h / 2, y0 - r - 0.8), name, size="footnotesize")

    h0, h1, h2 = IN * s, GAS * s, OUT * s
    top = y + h0
    band(0, 3.3, y, h0, BLUE, 0.55)
    band(3.3, 7.6, top - h1, h1, "#7DB4DC", 0.45)
    band(7.6, 11.2, top - h2, h2, BLUE, 0.55)
    down(3.3, y, h0 - h1, "39 lost")
    down(7.6, top - h1, h1 - h2, "24 lost")
    for x, name in ((3.3, "electrolyser"), (7.6, "fuel cell")):
        c.segment((x, y - 0.05 if x < 5 else top - h1 - 0.05), (x, top + 0.2), width=1.6)
        c.text((x, top + 0.45), name)
    c.text((1.6, y + h0 / 2 + 0.2), "electricity")
    c.text((1.6, y + h0 / 2 - 0.25), "100")
    c.text((5.6, top - h1 / 2 + 0.2), "hydrogen")
    c.text((5.6, top - h1 / 2 - 0.25), "61")
    c.text((9.6, top - h2 / 2 + 0.2), "electricity")
    c.text((9.6, top - h2 / 2 - 0.22), "37")
