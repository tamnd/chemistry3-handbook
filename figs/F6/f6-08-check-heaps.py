"""F6, Chapter 8, fig:smo-check-heaps. Four mixtures of a right and a left form, and three measured angles."""

from _f6_08 import FULL, HANDS, INK, SOURCE, canvas, card, figure, say, tint

MIX = (("A", 75), ("B", 50), ("C", 25), ("D", 10))
ANGLES = {"A": 6.0, "B": 0.0, "D": -9.6}
assert all(abs(12 * (2 * right - 100) / 100 - ANGLES[name]) < 1e-9 for name, right in MIX if name in ANGLES)


@figure("f6-08-check-heaps", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Four bars in two colours. A: 75 right, 25 left. B: 50 right, 50 left. C: 25 right, 75 left. D: 10 right, 90 left. Beside them are three measured angles: plus 6.0 degrees, 0 degrees, and minus 9.6 degrees. The pure right form turns by plus 12.0 degrees.")
def mixtures(c):
    canvas(c, FULL, 1.5)
    say(c, 0.75, 3.5, "parts right", pos="right", color=HANDS[1])
    say(c, 7.95, 3.5, "parts left", pos="left", color=HANDS[-1])
    for k, (name, right) in enumerate(MIX):
        y, x0, w = 2.75 - 0.82 * k, 0.75, 7.2
        say(c, 0.3, y, rf"\textbf{{{name}}}", color=SOURCE)
        m = x0 + w * right / 100
        for a, b, hand, share in ((x0, m, 1, right), (m, x0 + w, -1, 100 - right)):
            c.polygon([(a, y - 0.28), (b, y - 0.28), (b, y + 0.28), (a, y + 0.28)], color=HANDS[hand], fill=tint(HANDS[hand], 0.7), width=1.0)
            say(c, (a + b) / 2, y, str(share))
    say(c, 11.0, 3.5, "measured", color=INK)
    for k, words in enumerate(("$-9.6$°", "$+6.0$°", "0.0°")):
        y = 2.75 - 0.82 * k
        card(c, 9.8, y - 0.28, 12.2, y + 0.28, SOURCE, 0.95)
        say(c, 11.0, y, words)
    say(c, 11.0, 0.3, "pure right form: $+12.0$°", color=INK)
