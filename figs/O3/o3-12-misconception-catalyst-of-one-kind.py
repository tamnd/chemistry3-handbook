"""O3, Chapter 12: misconception catalyst of one kind."""

from _o3_12_draw import FULL, page, ACID, box, CENTRE, FREE, GREY, lines, tint, words, figure


@figure("o3-12-misconception-catalyst-of-one-kind", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A bottle with the words some acid and three arrows to three boxes. The first box shows free protons, the second "
            "an acid that hands its proton to a molecule, the third a molecule that changes its form. An eye of a pH-meter "
            "looks at the first box only.")
def misconception_catalyst_of_one_kind(c):
    page(c, FULL, 2.75)
    box(c, 6.8, 6.35, 3.0, 0.8, "some acid", ACID, strong=True)
    for x, title, talk in ((2.4, "free protons", ["The pH-meter", "sees them."]), (6.8, "an acid that hands over", ["It does not count", "this helper."]), (11.2, "another form", ["It does not count", "this change."])):
        c.arrow((6.8 + 0.25 * (x - 6.8), 5.9), (x, 5.25), color=ACID, width=1.2)
        c.rounded_rect(x - 2.0, 2.0, x + 2.0, 5.15, 0.12, color=GREY, width=0.9, fill="white")
        words(c, x, 4.8, title)
        lines(c, x, 1.0, talk, CENTRE if x < 3 else "mutedtext")
    for x, y in ((1.3, 3.9), (2.2, 3.3), (3.3, 4.0), (1.6, 2.6), (3.1, 2.7)):
        c.circle((x, y), 0.25, fill="white", color=FREE, width=1.1)
        words(c, x, y, "+", FREE)
    c.rounded_rect(5.2, 3.1, 6.1, 3.8, 0.1, fill=tint(ACID, 0.6), color=ACID, width=1.0)
    words(c, 5.65, 3.45, "A", ACID)
    c.circle((6.42, 3.45), 0.24, fill="white", color=FREE, width=1.1)
    words(c, 6.42, 3.45, "H", FREE)
    c.arrow((6.75, 3.45), (7.25, 3.45), color=FREE, width=1.2)
    c.circle((7.85, 3.45), 0.48, fill=tint(GREY, 0.6), color=GREY, width=1.0)
    for x, dot in ((10.1, False), (12.2, True)):
        c.circle((x, 3.45), 0.48, fill=tint(GREY, 0.6), color=GREY, width=1.0)
        c.circle((x + 0.45, 3.85), 0.2, fill="white" if not dot else FREE, color=FREE, width=1.0, dash="dashed" if not dot else "solid", layer=5)
    c.arrow((10.85, 3.45), (11.55, 3.45), color="ink", width=1.1)
