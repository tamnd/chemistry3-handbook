"""M1, Chapter 12, fig:rop-strain-of-five. The strain of five rings with one double bond, from the review of 2023."""

from _m1_12 import CYCLENE, FULL, GREY, ONE, STRAIN, W, figure, page, says, shape, tint, words

assert [round(STRAIN[n], 1) for n in (3, 4, 5, 6, 8)] == [228.0, 128.0, 28.5, 10.5, 31.0]


@figure("m1-12-strain-of-five-rings", size=(FULL, 2.55), kind="graph",
        alt="Five bars over five rings with one double bond. Three carbon atoms 228, four 128, five 28.5, six 10.5 and eight 31.0 kilojoules for each mole.")
def f(c):
    page(c, FULL, 2.55)
    y0, high = 1.75, 3.7
    for t in (0, 50, 100, 150, 200):
        y = y0 + high * t / 228
        c.segment((1.3, y), (W - 0.2, y), color="#D4D4D8", width=0.7)
        words(c, 1.15, y, str(t), GREY, "left")
    words(c, 0.2, 6.15, "ring strain, kJ/mol", pos="right")
    for k, (n, e) in enumerate(STRAIN.items()):
        x = 2.5 + 2.35 * k
        y = y0 + high * e / 228
        c.polygon([(x - 0.5, y0), (x + 0.5, y0), (x + 0.5, y), (x - 0.5, y)], fill=tint(ONE, 0.35), color=ONE, width=1.0)
        words(c, x, y + 0.27, f"{e:.0f}" if e > 100 else f"{e:.1f}")
        shape(c, CYCLENE[n], x, 0.8, bond=0.5)
    says(c, W - 0.2, 6.15, "computed")
