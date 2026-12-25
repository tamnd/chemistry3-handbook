"""O3, Chapter 10, fig:may-opening. Two liquids in two flasks, and a clock without hands."""

from _o3_10 import GREY, IN, OUT, flask, lines, math, number_box, page, words

from chb.figlib import FULL, figure

H = 2.7


@figure("o3-10-opening-two-bottles", size=(FULL, H), kind="drawing",
        alt="Two flasks with a liquid in each. One is marked with an electron pair: gives a pair. The other is marked with an empty place: wants a pair. Beside them a clock "
            "without hands, and three boxes: at once, by tomorrow, never.")
def bottles(c):
    page(c, FULL, H)
    for x, ink, t in ((1.75, IN, "gives a pair"), (5.05, OUT, "wants a pair")):
        flask(c, x, 1.35, 3.4, ink, 0.75, 0.42)
        lines(c, x, 0.75, [t], ink)
    for y in (1.95, 2.2):
        c.circle((1.75, y), 0.07, fill="ink", color="ink", width=0.4)
    c.circle((5.05, 2.07), 0.24, fill="white", color="ink", width=0.9, dash="densely dashed")
    words(c, 3.4, 3.2, "+")
    x, y, r = 8.4, 3.45, 1.55
    c.circle((x, y), r, fill="white", color="ink", width=1.4)
    for k in range(12):
        a = math.radians(30 * k)
        i = r - (0.3 if k % 3 == 0 else 0.18)
        c.segment((x + i * math.sin(a), y + i * math.cos(a)), (x + (r - 0.08) * math.sin(a), y + (r - 0.08) * math.cos(a)), color="ink", width=1.3 if k % 3 == 0 else 0.7)
    c.circle((x, y), 0.07, fill="ink", color="ink", width=0.5)
    words(c, x, y - 0.55, "?")
    words(c, x, 0.75, "when does it ring?")
    for k, t in enumerate(("at once", "by tomorrow", "never")):
        number_box(c, 11.9, 5.0 - 1.55 * k, 2.4, 0.8, t, GREY)
    words(c, 11.9, 0.75, "a question about a rate", "mutedtext")
