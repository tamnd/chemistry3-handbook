"""A2, Chapter 4, fig:frg-toluene-views. The two tall sticks of toluene, the ion that loses a hydrogen atom, and the sum of masses."""

from _a2_04 import FULL, GREY, ION, LOST, MASS, PAPER, Sheet, balls, figure, page, plus, record, tex, words

from chb.figlib import elements


@figure("a2-04-three-views-toluene", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a screen with the measured bars of toluene, the tallest at 91 and the next at 92. What the "
            "particles do: an ion of toluene with a plus, and below it the same ion without one hydrogen atom, with the plus, "
            "and the hydrogen atom apart. What the symbols say: 92.0615 minus 91.0542 is 1.0073, and a hydrogen atom has 1.0078.")
def three_views(c):
    page(c, FULL, 2.75)
    for k, title in enumerate(("What you see", "What the particles do", "What the symbols say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        words(c, x0 + 2.16, 6.62, title)
    c.rounded_rect(0.3, 0.75, 4.12, 5.7, 0.2, color="#334155", width=1.6, fill=PAPER)
    s = Sheet(c, (0.65, 3.85, 1.95, 4.85), 60, 96, "mass", (65, 92), "$m/z$", MASS, mark=False)
    for at, h in record("TOLUENE", 3):
        if at > 60:
            s.bar(at, h / 100, width=1.9)
    s.name(91, 1, "91", dx=-0.1)
    s.name(92, 0.56, "92", dx=0.25)
    balls(c, "toluene", 6.75, 4.75, 0.34, turn=20, tilt=15)
    plus(c, 8.35, 5.4, 0.17, ION)
    c.arrow((6.73, 3.55), (6.73, 2.95), color=GREY, width=1.3)
    balls(c, "toluene", 6.35, 1.85, 0.34, turn=20, tilt=15)
    plus(c, 5.05, 2.7, 0.17, ION)
    elements.atom(c, (8.35, 1.85), "H", 0.21, "none")
    words(c, 8.2, 2.4, "H atom", colour=LOST)
    words(c, 6.2, 0.55, "91, seen", colour=ION)
    x = 11.2
    words(c, x, 5.55, "ion before, " + tex("C7H8", "+"))
    words(c, x, 5.05, "92.0615", colour=ION)
    words(c, x, 4.35, "ion after, " + tex("C7H7", "+"))
    words(c, x, 3.85, "91.0542", colour=ION)
    c.segment((9.6, 3.35), (12.8, 3.35), color="ink", width=0.7)
    words(c, x, 2.85, "what left: 1.0073", colour=LOST)
    words(c, x, 1.95, "one H atom, computed:")
    words(c, x, 1.45, "1.0078")
