"""P4, Chapter 8, fig:pas-count-at-the-top. The short flat piece at the pass, the people on it, and the count."""

from _p4_08 import FORWARD, FULL, GREY, INK, LAND, PASS, SMALL, boxed, land, math, np, page, text, walker

from chb.figlib import figure

H = 2.75
A, B, T = 4.6, 8.9, 5.0
ON, RIGHT, MINUTES = 4, 2, 1
assert RIGHT / MINUTES * 60 == 120


def ground(x):
    d = max(A - x, 0, x - B)
    return T - 0.4 * d ** 1.6 / (1 + 0.12 * d)


@figure("p4-08-count-at-the-top", size=(FULL, H), kind="drawing",
        alt="A mountain pass from the side. Two stones mark a flat piece at the top. Four people stand on it: two walk to the right and two to the left. Below, three cards: four are on the "
            "piece, two go to the right, one minute from stone to stone. This makes two in a minute, 120 in an hour.")
def count(c):
    page(c, FULL, H)
    xs = np.linspace(0.1, 13.35, 140)
    land(c, [(x, ground(x)) for x in xs], 1.95)
    for x in (A, B):
        c.polygon([(x - 0.17, T), (x - 0.1, T + 0.27), (x + 0.08, T + 0.3), (x + 0.18, T)], color=INK, width=0.9, fill="#CBD5E1")
    for x, back in ((5.35, False), (6.3, True), (7.3, False), (8.15, True)):
        k = GREY if back else FORWARD
        walker(c, x, T + 0.03, 0.95, k, back=back)
        s = -1 if back else 1
        c.arrow((x - 0.32 * s, T + 1.25), (x + 0.36 * s, T + 1.25), color=k, width=1.4)
    for x, back in ((1.2, False), (2.9, False), (2.0, True), (11.3, False), (12.6, True)):
        walker(c, x, ground(x), 0.6, "muted", back=back)
    c.arrow((A, T - 0.35), (B, T - 0.35), color=PASS, width=0.9, both=True)
    text(c, (A + B) / 2, T - 0.72, "one minute", PASS, size=SMALL)
    for i, (words, k) in enumerate(((("how many are on it?", "4"), PASS), (("how many go right?", "2, one half"), FORWARD), (("how fast?", "1 piece in 1 minute"), INK),
                                    (("together", "2 in a minute, 120 in an hour"), FORWARD))):
        x0, wide = (0.1, 3.2, 6.3, 9.0)[i], (2.95, 2.95, 2.55, 4.35)[i]
        boxed(c, x0, 0.12, x0 + wide, 1.32, *words, color=k)
