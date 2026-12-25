"""T1, Preface, fig:t1-line-round-a-day. A person as a box for one day."""

from _t1 import GONE, LINE, MASS, WATER, dotted_box, page, tint, words

from chb.figlib import FULL, figure

H = 2.45
IN = (("water, in drinks and food", 3217 + 760, WATER), ("oxygen from the air", 895, MASS), ("dry food", 800, "#4D7C0F"))
OUT = (("with the breath and through the skin", 2946 + 27, WATER), ("in the toilet", 1420 + 61 + 101 + 32, GONE), ("carbon dioxide", 1085, MASS))
ALL = sum(m for _, m, _ in IN)
assert ALL == sum(m for _, m, _ in OUT) == 5672
K = 3.6 / ALL                                          # centimetres for one gram


@figure("t1-00-line-round-a-day", size=(FULL, H), kind="drawing",
        alt="A box with the words one person, one day, and a dotted orange line round it. From the left three bands go in: 3977 grams of water, 895 grams of oxygen and 800 grams of dry food. To the right three bands go out: 2973 grams with the breath and through the skin, 1614 grams in the toilet and 1085 grams of carbon dioxide. The bands are as wide as their masses, and both sides add up to 5672 grams.")
def day(c):
    page(c, FULL, H)
    y0, x0, x1 = 1.15, 5.45, 8.0
    for side, rows in ((-1, IN), (1, OUT)):
        y = y0 + ALL * K
        for name, m, ink in rows:
            a, b = (x0 - 1.35, x0) if side < 0 else (x1, x1 + 1.35)
            c.polygon([(a, y - m * K), (b, y - m * K), (b, y), (a, y)], fill=tint(ink, 0.55), color="white", width=1.2)
            c.arrow((a + 0.25, y - m * K / 2), (b - 0.25, y - m * K / 2), color=ink, width=1.3)
            x, pos = (a - 0.15, "left") if side < 0 else (b + 0.15, "right")
            first, second = {"water, in drinks and food": ("water, in drinks", "and food"), "with the breath and through the skin": ("breath and skin,", "nearly all water")}.get(name, (name, None))
            lines = [first, second, f"{m} g"] if second else [f"{first}, {m} g"]
            words(c, x, y - m * K / 2, lines, pos=pos, gap=0, line=0.4)
            y -= m * K
        words(c, (x0 - 0.7) if side < 0 else (x1 + 0.7), 0.35, "5672 g in" if side < 0 else "5672 g out")
    c.rounded_rect(x0, y0, x1, y0 + ALL * K, 0.12, color="ink", width=1.0, fill="white")
    words(c, (x0 + x1) / 2, y0 + ALL * K / 2, ["one person,", "one day"])
    dotted_box(c, x0 - 0.3, y0 - 0.3, x1 + 0.3, y0 + ALL * K + 0.3)
    words(c, (x0 + x1) / 2, y0 + ALL * K + 0.68, "the line", colour=LINE)
