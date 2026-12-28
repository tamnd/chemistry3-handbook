"""B2, Chapter 4, fig:nad-check-flavin. Three enzymes with their electrons."""

from _b2_04 import ELECTRON, GREY, electron, page, say, tint
from chb.figlib import FULL, figure

H = 2.5


@figure("b2-04-check-flavin", size=(FULL, H), kind="drawing",
        alt="Three rows, A, B and C, each with a box in the middle. A: two dots come together from the left, and two dots leave together to the "
            "right. B: two dots come together, and they leave one after the other. C: one dot comes at a time, and one leaves at a time.")
def draw(c):
    page(c, FULL, H)
    def dots(x, y, n):
        for u in ((0,), (-0.13, 0.13))[n - 1]:
            electron(c, x + u, y, 0.1)
    for k, (name, come, go) in enumerate((("A", 2, 2), ("B", 2, 1), ("C", 1, 1))):
        y = 5.1 - 2.0 * k
        say(c, 0.6, y, r"\textbf{" + name + "}")
        c.rounded_rect(5.3, y - 0.6, 8.1, y + 0.6, 0.3, color=GREY, width=1.2, fill=tint(GREY, 0.9))
        say(c, 6.7, y, "enzyme " + name)
        for (a, b), n in (((1.5, 5.1), come), ((8.3, 11.9), go)):
            if n == 2:
                c.arrow((a, y), (b, y), color=ELECTRON, width=1.8)
                dots((a + b) / 2, y + 0.3, 2)
            else:
                for dy in (0.25, -0.35):
                    c.arrow((a, y + dy), (b, y + dy), color=ELECTRON, width=1.0)
                    dots((a + b) / 2 + (0.5 if dy > 0 else -0.5), y + dy + 0.22, 1)
