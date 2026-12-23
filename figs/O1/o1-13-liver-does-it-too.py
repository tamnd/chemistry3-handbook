"""O1, Chapter 13, fig:oxy-liver. Ethanol, ethanal and ethanoic acid in the liver, with two enzymes and the carrier of the electrons."""

from _o1_13 import OUT, WRONG, lines, page, panel, star, words

from chb.figlib import FULL, figure

H = 2.5
RED = "#C8102E"
C3 = (180, "H_3C", 1, "ink", -0.13)


@figure("o1-13-liver-does-it-too", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three molecules in a row: ethanol, ethanal with the word poison, and ethanoic acid. Over the first arrow stands: first enzyme, and over the second one: second enzyme. "
            "Under each arrow a carrier NAD plus comes in and leaves as NADH with a hydrogen atom and its pair.")
def liver(c):
    page(c, FULL, H)
    y = 4.0
    panel(c, 5.15, 2.35, 8.3, 5.85, WRONG, 0.92)
    star(c, (1.75, y), (C3, (90, "H", 1, OUT), (270, "H", 1, OUT), (0, "OH", 1, RED, 0.13)), bond=0.9)
    star(c, (6.8, y), (C3, (50, "O", 2, RED), (-50, "H", 1, OUT)), bond=0.9)
    star(c, (11.75, y), (C3, (50, "O", 2, RED), (-50, "OH", 1, RED, 0.13)), bond=0.9)
    words(c, 1.75, 2.65, "ethanol")
    words(c, 6.72, 2.65, "ethanal")
    words(c, 11.75, 2.65, "ethanoic acid")
    words(c, 6.72, 5.5, "poison", WRONG)
    for x0, x1, name in ((3.3, 4.95, "first"), (8.5, 10.15, "second")):
        c.path([(x0, y), (x1, y)], color="ink", width=1.1, arrow="->")
        lines(c, (x0 + x1) / 2, y + 0.65, [name, "enzyme"], "accent")
        m = (x0 + x1) / 2
        t = [k / 20 for k in range(21)]
        c.path([(m - 0.95 + 1.9 * s, 1.55 + 7.2 * s * (1 - s)) for s in t], color=OUT, width=1.0, arrow="->")
        words(c, m - 1.05, 1.15, "$\\mathrm{NAD^+}$")
        words(c, m + 1.05, 1.15, "$\\mathrm{NADH}$")
        words(c, m, 0.45, "takes 2 electrons", OUT)
