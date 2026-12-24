"""F6, Chapter 11, fig:irb-check-parts. Three glasses with four formula units each: potassium chloride, sugar, potassium sulphate."""

from _f6_11 import FULL, GREEN, GREY, SLIP, VIOLET, WOOD, ball, beaker, bold, figure, page, rect, say, spots, tint


@figure("f6-11-check-parts", size=(FULL, 2.2), aspect="auto", kind="particles",
        alt="Three glasses with the letters A, B and C. Glass A holds eight charged particles, four with a plus and four with a minus. Glass B holds four pieces without a charge. Glass C holds twelve charged particles, eight with a plus and four larger ones with a minus.")
def check(c):
    page(c, FULL, 2.2)
    for x, name in ((0.3, "A"), (4.83, "B"), (9.36, "C")):
        top = beaker(c, x, 0.9, x + 3.8, 4.7, 0.92)
        say(c, x + 1.9, 5.15, bold(name), size="small")
        n = {"A": 8, "B": 4, "C": 12}[name]
        for k, (px, py) in enumerate(spots(x + 0.38, 1.25, x + 3.42, top - 0.38, n, 0.76, 9)):
            if name == "B":
                rect(c, px - 0.3, py - 0.17, px + 0.3, py + 0.17, WOOD, tint(WOOD, 0.55), 1.0)
            elif name == "A":
                ball(c, px, py, 0.22, "+" if k % 2 else "-", VIOLET if k % 2 else GREEN)
            else:
                ball(c, px, py, 0.22 if k % 3 else 0.28, "+" if k % 3 else "-", VIOLET if k % 3 else SLIP)
    say(c, 6.73, 0.35, "four formula units in each glass", color=GREY)
