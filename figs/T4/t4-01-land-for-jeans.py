"""T4, Chapter 1, Section 4. Three areas on one scale."""

from _t4_01 import FIELD, FULL, GREY, INDIGO, YIELD, figure, page, rect, says, tint, words

COLOURS = "real"
H = 2.65
TODAY = 80e6 / YIELD / 100                   # square kilometres
K = 0.0195                                   # centimetres for one kilometre
AREAS = [("indigo of 1897", 7000, tint(FIELD, 0.35)), ("the blue of today, from plants", TODAY, tint(INDIGO, 0.3)), ("Denmark", 43000, tint(GREY, 0.7))]
assert round(TODAY, -3) == 45000


@figure("t4-01-land-for-jeans", size=(FULL, H), kind="drawing",
        alt="Three squares on one scale. The indigo of 1897 has 7000 square kilometres. The blue of today from plants would need 45,000 square kilometres. Denmark has 43,000. A bar shows 100 kilometres.")
def way(c):
    page(c, FULL, H)
    for x, (name, a, fill) in zip((1.75, 6.0, 11.0), AREAS):
        s = K * a ** 0.5
        rect(c, x - s / 2, 1.55, x + s / 2, 1.55 + s, width=1.1, fill=fill)
        words(c, x, 1.55 + s / 2, [f"{round(a, -3):,.0f}".replace(",", "{,}") if a > 9999 else "7000", "km²"], colour="white" if name.startswith("the") else "ink")
        words(c, x, 1.2, name)
    c.segment((0.6, 0.45), (0.6 + 100 * K, 0.45), width=2.0)
    words(c, 0.75 + 100 * K, 0.45, "100 km", pos="right")
    says(c, 13.2, 0.45, "computed, and Denmark is drawn as a square")
