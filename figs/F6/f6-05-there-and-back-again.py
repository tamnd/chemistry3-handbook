"""F6, Chapter 5, fig:tpo-there-back. The two ways of the red powder with the numbers of the Traite, pages 36 to 39. The gas columns have the same scale."""

from _f6_05 import AIR, FULL, GLASS, GREY, INK, METAL, RED, SOURCE, STONE, W, WATER, box, card, figure, heap, page, say, tint


def column(c, x, y, w, h, fill):
    box(c, x, y, x + w, y + h, fill, GLASS, 1.2)


@figure("f6-05-there-and-back-again", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two panels. There: a column of 50 cubic inches of air becomes a column of 42 to 43, and red matter of 45 grains lies "
            "on the metal. Back again: 45 grains of red matter become 41 and a half grains of metal and a small column of 7 to 8 "
            "cubic inches of gas.")
def there_and_back_again(c):
    page(c, FULL, 2.75)
    k = 3.1 / AIR[0]                                              # cm for one cubic inch
    card(c, 0.05, 0.1, 7.45, 6.85, GREY, k=0.98)
    card(c, 7.65, 0.1, W - 0.05, 6.85, GREY, k=0.98)
    say(c, 0.35, 6.45, r"\textbf{There}", pos="right", color=SOURCE)
    say(c, 7.95, 6.45, r"\textbf{Back again}", pos="right", color=SOURCE)
    foot = 2.3
    column(c, 0.55, foot, 1.5, k * AIR[0], tint(WATER, 0.6))
    say(c, 1.3, 5.75, "50 cubic inches")
    say(c, 1.3, 1.9, "air")
    c.arrow((2.35, 3.8), (3.35, 3.8), color=GREY, width=1.5)
    mid = (AIR[1] + AIR[2]) / 2
    column(c, 3.65, foot, 1.5, k * mid, tint(STONE, 0.6))
    c.rounded_rect(3.65, foot + k * mid, 5.15, foot + k * AIR[0], 0.02, color=SOURCE, width=1.1, dash="dashed", fill="white")
    say(c, 4.4, foot + k * mid - 0.35, "42 to 43")
    say(c, 5.3, foot + k * (mid + AIR[0]) / 2, "7 to 8 gone", pos="right", color=SOURCE)
    say(c, 4.4, 1.9, "spoiled air")
    heap(c, 6.3, 2.72, 1.0, 0.36, RED)
    c.path([(5.7, 2.95), (5.75, 2.6), (6.85, 2.6), (6.9, 2.95)], color=METAL, width=1.6)
    say(c, 6.3, 1.9, ["red matter:", "45 grains"], color=RED)
    heap(c, 8.6, 3.62, 1.0, 0.36, RED)
    c.path([(8.0, 3.85), (8.05, 3.5), (9.15, 3.5), (9.2, 3.85)], color=METAL, width=1.6)
    say(c, 8.6, 2.95, ["red matter:", "45 grains"], color=RED)
    c.arrow((9.45, 3.9), (10.3, 4.6), color=GREY, width=1.5)
    c.arrow((9.45, 3.5), (10.3, 2.5), color=GREY, width=1.5)
    column(c, 10.75, 4.55, 1.5, k * 7.5, tint(SOURCE, 0.7))
    say(c, 11.5, 5.4, "gas", color=SOURCE)
    say(c, 11.5, 4.15, ["7 to 8", "cubic inches"], color=SOURCE)
    c.circle((11.5, 2.35), 0.27, n=36, color=METAL, fill=tint(METAL, 0.45), width=1.1)
    say(c, 11.5, 1.75, ["liquid metal:", r"41\,\textonehalf\ grains"], color=INK)
