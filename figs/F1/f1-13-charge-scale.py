"""F1, Chapter 13, fig:num-charge-scale. The plus and the minus charge of lemon juice with soda on two pans, at three guesses."""

from _f1_13 import C_LEMON, LEMON, MINUS, PLUS, ROOT, charge

from chb.figlib import FULL, figure, tint

GUESS = ((4.0, "too low"), (LEMON[4], "it balances"), (6.0, "too high"))
WANT = (("0.5001", "0.307"), ("0.5000", "0.500"), ("0.5000", "0.666"))


@figure("f1-13-charge-scale", size=(FULL, 2.5), kind="drawing",
        alt="Three pair scales, one for each guess of the pH. At pH 4 the pan with the plus charge, 0.500, is lower than the pan with the "
            "minus charge, 0.307. At pH 5.03 both have 0.500 and the beam is level. At pH 6 the minus pan, 0.666, is lower.")
def charge_scale(c):
    for i, ((p, words), want) in enumerate(zip(GUESS, WANT, strict=True)):
        plus, minus = 10 ** -p + 0.5, C_LEMON * charge(10 ** -p)
        assert (f"{plus:.4f}", f"{minus:.3f}") == want
        x = 3.2 + 7.0 * i
        d = 4.0 * (minus - plus)                        # how much the plus side is up
        d = max(-0.6, min(0.6, d))
        c.path([(x, 0), (x, 5.0)], width=2.2)
        c.path([(x - 0.8, 0), (x + 0.8, 0)], width=2.2)
        c.path([(x - 1.75, 5.0 + d), (x + 1.75, 5.0 - d)], width=2.6)
        c.circle((x, 5.0), 0.14, fill="white", width=1.0)
        for s, y, value, colour, sign in ((-1.75, 5.0 + d, plus, PLUS, "+"), (1.75, 5.0 - d, minus, MINUS, "-")):
            for t in (-0.95, 0.95):
                c.path([(x + s, y), (x + s + t, y - 2.6)], width=0.6, color="muted")
            c.path([(x + s - 1.15, y - 2.6), (x + s + 1.15, y - 2.6)], width=2.0)
            high = 2.6 * value
            c.polygon([(x + s - 0.8, y - 2.55), (x + s + 0.8, y - 2.55), (x + s + 0.8, y - 2.55 + high), (x + s - 0.8, y - 2.55 + high)],
                      fill=tint(colour, 0.7), color=colour, width=0.8)
            c.label((x + s, y - 2.55 + high / 2), sign, pos="center", color=colour, size="large")
            c.text((x + s, y - 3.05), f"{value:.3f}", pos="center", color=colour)
        c.text((x, 7.0), f"guess: pH {p:.3g}", pos="center")
        c.text((x, -0.75), words, pos="center", color=ROOT if i == 1 else "ink")
    c.view(-0.2, 20.4, -1.2, 7.5)
