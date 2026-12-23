"""F3, Chapter 1, fig:val-what-stays. Two displays, their difference and a quotient of differences, cut into the true mass and the two faults."""

from _f3_01 import LATER, MEAN, READ, tint

from chb.figlib import FULL, figure

C, Z, BOWL, FLOUR, PART = 1.01, 3, 400, 250, 100       # the numbers of ex:val-factor; PART is flour that is taken out again
R1, R2 = C * BOWL + Z, C * (BOWL + FLOUR) + Z
assert (round(R1, 6), round(R2, 6), round(R2 - R1, 6), round(C * PART, 6)) == (407, 659.5, 252.5, 101)
assert abs(C * PART / (R2 - R1) - PART / FLOUR) < 1e-12 and f"{C * PART / (R2 - R1):.2f}" == "0.40"


@figure("f3-01-what-stays", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="Three rows of bars. The display 659.5 grams has 3 grams of zero, 650 grams of true mass and 6.5 grams of extra. The display 407 grams "
            "has 3 grams of zero, 400 grams of true mass and 4 grams of extra. The difference 252.5 grams has 250 grams of true mass and "
            "2.5 grams of extra, and no zero. The quotient 101 to 252.5 is 0.40, the same as 100 to 250.")
def what_stays(c):
    c.view(0, 381.6, 6, 196.8)
    k, x0, h = 0.31, 88, 19
    extra = 5.4                                        # points for one gram of the two faults, much more than the scale of the masses

    def row(y, words, zero, true, more, what):
        x = x0
        c.text((x0 - 6, y + h / 2), words, pos="left", gap=0)
        if zero:
            c.polygon([(x, y), (x + extra * zero, y), (x + extra * zero, y + h), (x, y + h)], fill=tint(MEAN, 0.45), color=MEAN, width=0.8)
            c.text((x + extra * zero / 2, y + h / 2), str(zero), gap=0)
            x += extra * zero
        c.polygon([(x, y), (x + k * true, y), (x + k * true, y + h), (x, y + h)], fill=tint(READ, 0.78), color=READ, width=0.8)
        c.text((x + k * true / 2, y + h / 2), what, gap=0)
        x += k * true
        w = extra * more
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(LATER, 0.5), color=LATER, width=0.8)
        c.text((x + w + 4, y + h / 2), f"{more:g} g", pos="right", gap=0, color=LATER)

    c.text((x0 + 8, 188), "zero, 3 g", gap=0, color=MEAN)
    c.text((x0 + 118, 188), "true mass", gap=0, color=READ)
    c.text((x0 + 235, 188), "1 percent extra", gap=0, color=LATER)
    row(158, "659.5 g", Z, BOWL + FLOUR, 6.5, "bowl and flour, 650 g")
    row(131, "407 g", Z, BOWL, 4, "bowl, 400 g")
    c.text((x0 - 50, 131 + h / 2), "$-$", gap=0)
    c.segment((22, 122), (x0 + 262, 122), color="muted", width=0.7)
    row(95, "252.5 g", 0, FLOUR, 2.5, "flour, 250 g")
    c.text((x0 + 190, 95 + h / 2), "the zero is gone", pos="right", gap=0)
    row(50, "101 g", 0, PART, 1, "100 g")
    c.segment((22, 43), (x0 + 105, 43), width=0.8)
    row(17, "252.5 g", 0, FLOUR, 2.5, "250 g")
    c.text((x0 + 112, 43), "$=$ 0.40", pos="right", gap=0)
    c.text((x0 + 190, 43), "both faults are gone", pos="right", gap=0)
    c.text((x0 - 88, 109 - 4), "difference", pos="right", gap=0, color="muted")
    c.text((x0 - 88, 78), "quotient", pos="right", gap=0, color="muted")
