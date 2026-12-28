"""T4, Chapter 13: the life of a plant from 2026 to 2066"""

from _t4_13 import BACK, figure, FULL, GONE, MARK, page, says, STEEL, tint, tonne, words, works

H = 2.35


@figure("t4-13-forty-years-of-a-plant", size=(FULL, H), kind="graph",
        alt="A line from 2026 to 2066. Wear parts are changed every few years, the route with natural gas stays for all forty years, and the carbon dioxide grows to 43 million tonnes.")
def f(c):
    page(c, FULL, H)
    X = lambda year: 1.0 + (year - 2026) * 0.28

    def row(y, text, ink="ink"):
        words(c, X(2026) - 0.05, y, text, pos="right", colour=ink)

    c.segment((X(2026), 2.75), (X(2066), 2.75), width=2.4)
    for year in (2026, 2036, 2046, 2056, 2066):
        c.segment((X(year), 2.6), (X(year), 2.9), width=1.6)
        words(c, X(year), 2.3, str(year))
    works(c, X(2026) + 0.15, 2.85, 0.42)
    words(c, 2.0, 3.35, "first tonne", pos="right")
    words(c, X(2066) - 0.1, 3.35, "last tonne", pos="left")
    row(5.55, "catalysts, tubes and pumps: changed when they are worn", STEEL)
    for year in range(2031, 2066, 5):
        c.circle((X(year), 5.05), 0.11, color=STEEL, width=1.4, fill="#ffffff", layer=MARK)
    c.segment((X(2026), 4.5), (X(2066), 4.5), color=GONE, width=5)
    row(4.12, "the route, natural gas: stays", GONE)
    c.polygon([(X(2026), 0.75), (X(2066), 0.75), (X(2066), 1.65)], fill=tint(GONE, 0.5), color=GONE, width=1.0, layer=BACK)
    row(1.5, "carbon dioxide so far")
    words(c, X(2066) - 0.12, 1.02, "43 million tonnes", pos="left")
    says(c, 13.2, 0.25, "our round numbers")
