"""O3, Chapter 12: answer three buffers."""

from _o3_12_draw import FULL, page, axes, BASE, computed, GREY, lines, model, words, figure


@figure("o3-12-answer-three-buffers", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The three slopes against the part of the buffer that is base. The points at 0.09, 0.50 and 0.91 lie on a line "
            "through zero that reaches 10 times ten to the minus three at the part 1.")
def answer_three_buffers(c):
    page(c, FULL, 2.6)
    at = axes(c, (1.6, 9.0, 1.1, 5.6), (0, 1.05), (0, 11), [0, 0.25, 0.5, 0.75, 1], [0, 2, 4, 6, 8, 10], "part of the buffer that is base", "slope in $10^{-3}$ L/(mol s)")
    c.path([at(0, 0), at(1, 10)], color=BASE, width=1.6)
    c.path([at(1, 0), at(1, 10), at(0, 10)], color=GREY, width=0.7, dash="dashed")
    for ph in (4, 5, 6):
        part = 1 / (1 + 10 ** (5.0 - ph))
        computed(c, *at(part, 10 * part), BASE, 0.1)
        words(c, at(part, 0)[0] + (0.3 if ph == 4 else -0.2), at(0, 10 * part)[1] + (-0.06 if ph == 4 else 0.2), f"pH {ph}.0", pos="right" if ph == 4 else "left")
    lines(c, 9.6, 4.6, ["base only: 0.010 L/(mol s)", "acid only: zero"], BASE, pos="right")
    model(c, 13.4, 0.4)
