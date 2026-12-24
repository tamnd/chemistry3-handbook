"""F6, Chapter 5, fig:tpo-grains. The sum of the red powder on a balance and as a bar of true lengths, in grains."""

from _f6_05 import FULL, GLASS, METAL, POWDER, QUICK, RED, SOURCE, W, balance, box, figure, heap, page, say, tint


@figure("f6-05-forty-five-grains", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A level balance: on the left pan a heap of red powder, on the right pan a drop of metal and a small bottle of gas. "
            "Under it two bars of the same length: red powder 45 grains; metal 41 and a half grains with a short piece of 3 and a "
            "half grains of gas at the end.")
def forty_five_grains(c):
    page(c, FULL, 2.5)
    pans = balance(c, W / 2, 2.75, 2.6, h=3.0)
    heap(c, pans[0][0], pans[0][1] - 0.02, 1.2, 0.5, RED)
    c.circle((pans[1][0] - 0.38, pans[1][1] + 0.17), 0.26, n=32, color=METAL, fill=tint(METAL, 0.4), width=1.1)
    x, y = pans[1][0] + 0.32, pans[1][1]
    c.polygon([(x - 0.2, y), (x + 0.2, y), (x + 0.2, y + 0.42), (x + 0.07, y + 0.55), (x + 0.07, y + 0.72), (x - 0.07, y + 0.72), (x - 0.07, y + 0.55), (x - 0.2, y + 0.42)],
              color=GLASS, fill=tint(SOURCE, 0.75), width=1.1)
    say(c, pans[0][0] - 1.62, 4.1, ["red", "powder"], color=RED)
    say(c, pans[1][0] + 1.72, 4.1, ["metal", "and gas"])
    k = 12.4 / POWDER
    box(c, 0.5, 1.62, 0.5 + k * POWDER, 2.12, tint(RED, 0.45), RED, 1.0)
    box(c, 0.5, 0.95, 0.5 + k * QUICK, 1.45, tint(METAL, 0.45), METAL, 1.0)
    box(c, 0.5 + k * QUICK, 0.95, 0.5 + k * POWDER, 1.45, tint(SOURCE, 0.6), SOURCE, 1.0)
    say(c, 6.7, 1.87, "red powder: 45 grains")
    say(c, 6.2, 1.2, r"liquid metal: 41\,\textonehalf\ grains")
    say(c, 0.5 + k * (QUICK + POWDER) / 2, 0.55, r"gas: 3\,\textonehalf", color=SOURCE)
