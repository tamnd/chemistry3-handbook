"""P6, Chapter 10, fig:vir-a-and-b. The room inside gives b, and the room of the valley times its depth gives a."""

from _p6_10 import BACK, ENERGY, FACTOR, FULL, GREY, R, WELL, ball, card, closed, page, rect, tint, words

from chb.figlib import figure


@figure("p6-10-a-and-b-from-the-well", size=(FULL, 2.6), kind="drawing",
        alt="Two drawings. Left: a grey ball with the radius d, and the words four times the volume of the molecules is b. "
            "Right: a coloured shell around it, and beside it a deep block for the depth of the valley. Their product is a.")
def fig(c):
    page(c, FULL, 2.6)
    d = 1.05
    c.circle((2.2, 3.5), d, color=GREY, width=1.1, fill=tint(GREY, 0.75))
    ball(c, 2.2, 3.5, d / 2)
    words(c, 2.2, 5.9, "the hole")
    words(c, 2.2, 1.55, "room inside $d$")
    card(c, 0.6, 0.35, 3.8, 1.1, "$b$ = 0.0365 L/mol", color=GREY)
    c.circle((7.0, 3.5), 1.7 * d, color=FACTOR, width=1.1, fill=tint(FACTOR, 0.72))
    c.circle((7.0, 3.5), d, color=GREY, width=1.0, fill="white", dash="dashed")
    words(c, 7.0, 5.9, "the hill")
    words(c, 7.0, 1.4, "room of the valley", color=FACTOR)
    words(c, 9.3, 3.5, "×", size="large")
    c.path([(10.0, 5.1), (10.0, 2.3), (12.3, 2.3), (12.3, 4.3), (13.1, 4.3)], color=ENERGY, width=2.0)
    rect(c, 10.0, 2.3, 12.3, 4.3, color=None, fill=ENERGY, k=0.85, layer=BACK)
    c.arrow((11.15, 4.3), (11.15, 2.35), width=1.0)
    words(c, 11.45, 3.3, "$\\varepsilon$")
    words(c, 11.2, 1.85, "depth", color=ENERGY)
    a = closed(WELL[0]) * (WELL[1] ** 3 - 1) * R * WELL[2] * 1e-5
    assert f"{a:.2f}" == "1.10" and f"{closed(WELL[0]) / 1000:.4f}" == "0.0365"
    card(c, 7.6, 0.35, 12.3, 1.1, "$a$ = 1.10 L² bar/mol²", color=FACTOR)
