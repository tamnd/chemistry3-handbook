"""F3, Chapter 7, fig:rep-three-lines-one-story. The three numbers behind the plus-minus as lengths, and the steps between them."""

from _f3_07 import MEAN, RANGE, SPREAD, S, T95, U, tint

from chb.figlib import FULL, figure

WIDE95 = T95[3] * U
assert [f"{v:.4f}" for v in (S, U, WIDE95)] == ["0.0018", "0.0009", "0.0029"] and abs(S / U - 2) < 1e-12 and T95[3] == 3.18


@figure("f3-07-three-lines-one-story", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Three boxes in a row. The first has a bar for 0.0018 grams, the scatter of one weighing. The second has a bar half as long for 0.0009 grams, "
            "the uncertainty of the mean. The third has a bar for 0.0029 grams, the range for 95 of 100. Arrows lead both ways: divided by "
            "the root of 4 and times the root of 4 between the first two, times 3.18 and divided by 3.18 between the last two.")
def three_lines_one_story(c):
    c.view(0, 381.6, 0, 115.2)
    w, k = 97, 27500
    xs = (2, 142.3, 282.6)
    for x, v, colour, name, more in zip(xs, (S, U, WIDE95), (SPREAD, MEAN, RANGE), ("scatter of", "uncertainty", "range for"),
                                        ("one weighing, $s$", "of the mean, $u$", "95 of 100"), strict=True):
        c.rounded_rect(x, 14, x + w, 108, 5, color=colour, width=0.9, fill=tint(colour, 0.9))
        c.text((x + w / 2, 97), name, gap=0)
        c.text((x + w / 2, 84), more, gap=0)
        m, half = x + w / 2, k * v / 2
        c.segment((m - half, 54), (m + half, 54), color=colour, width=3.2)
        for e in (m - half, m + half):
            c.segment((e, 47), (e, 61), color=colour, width=1.2)
        c.text((m, 31), f"{v:.4f} g", gap=0)
    for a, there, back in ((xs[0] + w, r"$\div\sqrt{4}$", r"$\times\sqrt{4}$"), (xs[1] + w, r"$\times\,3.18$", r"$\div\,3.18$")):
        c.arrow((a + 4, 66), (a + 39.3, 66), width=1.2)
        c.arrow((a + 39.3, 46), (a + 4, 46), width=1.2)
        c.text((a + 21.6, 78), there, gap=0)
        c.text((a + 21.6, 33), back, gap=0)
