"""F6, Chapter 10, fig:dye-where. The indigo of one year by place, as Henry Roscoe estimated it in 1881 (gardner1915, page 71)."""

from _f6_10 import BLUE, FULL, GREY, SOURCE, bold, figure, page, rect, say, tint

PLACES = (("Bengal and the north of India", 2000, "8,000,000 lb"), ("Madras", 400, "2,200,000 lb"), ("Manila, Java, Bombay and others", 500, ""), ("Central America", 600, "2,250,000 lb"), ("China and others, used there", 500, "no weight"))
assert sum(v for _, v, _ in PLACES) == 4000


@figure("f6-10-where-indigo-came-from", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Five bars of value in thousand pounds sterling. Bengal and the north of India 2000, with 8,000,000 lb; Madras 400, with 2,200,000 lb; Manila, Java, Bombay and others 500; Central America 600, with 2,250,000 lb; China and others 500, no weight.")
def where(c):
    page(c, FULL, 1.95)
    x0, k = 5.2, 4.6 / 2000
    for n, (name, v, weight) in enumerate(PLACES):
        y = 4.3 - 0.68 * n
        say(c, x0 - 0.15, y, name, pos="left")
        rect(c, x0, y - 0.22, x0 + k * v, y + 0.22, BLUE, tint(BLUE, 0.3 if n < 2 else 0.6), 0.8)
        say(c, x0 + k * v + 0.12, y, bold(f"£{v * 1000:,}"), pos="right", color=SOURCE)
        if weight:
            say(c, x0 + k * v + (2.0 if n == 0 else 1.75), y, weight, pos="right", color=GREY)
    c.segment((x0, 1.2), (x0, 4.7), color=GREY, width=1.1)
    say(c, 6.7, 0.75, "value of one year, together £4,000,000; dark: Bengal, the north of India and Madras", color=GREY)
