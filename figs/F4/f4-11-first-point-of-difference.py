"""F4, Chapter 11, fig:han-first-point. Two groups are compared atom by atom from the highest one, and the first difference decides."""

from _f4_11 import GOOD, badge, branches, disc, note, of_groups, page, sets, sphere, tint

from chb.figlib import FULL, figure

COLOURS = "real"
PAIRS = ((r"$\mathrm{CH_2OH}$", "CO", r"$\mathrm{C(CH_3)_3}$", "C(C)(C)C"), (r"$\mathrm{CH(CH_3)_2}$", "C(C)C", r"$\mathrm{CH_2CH_3}$", "CC"))


@figure("f4-11-first-point-of-difference", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="Two comparisons. CH2OH with O, H, H beats C(CH3)3 with C, C, C, because the first pair is O against C. CH(CH3)2 with C, C, H beats "
            "CH2CH3 with C, H, H, because the first pair is equal and the second is C against H.")
def first_point(c):
    page(c, FULL, 1.45)
    for k, (up, one, down, two) in enumerate(PAIRS):
        x = 0.3 + 6.9 * k
        a, b = branches(of_groups(one, two, "[H]"), 0)[:2]
        assert sphere(a, 1) != sphere(b, 1) and sets(a, 1) > sets(branches(of_groups(two), 0)[0], 1)
        first = next(m for m in range(3) if sets(a, 1)[0][m] != sets(b, 1)[0][m])
        assert first == k
        c.rounded_rect(x + 2.35 + 0.85 * first, 0.75, x + 3.05 + 0.85 * first, 2.95, 0.12, color=GOOD, width=1.0, fill=tint(GOOD, 0.85))
        for y, words, node in ((2.45, up, a), (1.25, down, b)):
            c.text((x + 0.95, y), words)
            for m, s in enumerate(sphere(node, 1)[0]):
                disc(c, (x + 2.7 + 0.85 * m, y), s.symbol, s.copy)
        badge(c, (x + 5.35, 2.45), 1, 0.19)
        badge(c, (x + 5.35, 1.25), 2, 0.19)
        note(c, (x + 2.7 + 0.85 * first, 0.4), "decides")
