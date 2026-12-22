"""F2, Chapter 1, fig:rsk-grid. Nine examples from one kitchen on a grid of how bad and how likely. The places are guesses of this book."""

from _f2_01 import CALM, HOT, tint, words

from chb.figlib import FULL, figure

LIKELY = ("in 1000 years", "in 100 years", "in ten years", "in a year", "in a week")
BAD = ("a plaster", "a doctor", "hospital", "for life", "death")
CASES = (("a small cut", 5, 1), ("a broken glass", 4, 1), ("the steam of the kettle", 4, 2), ("the knife in the washing water", 3, 2), ("a wet floor", 3, 3),
         ("burning oil, the cook is there", 2, 3), ("a child pulls at the pan", 2, 4), ("burning oil, nobody is there", 2, 5), ("a gas leak in the night", 1, 5))


@figure("f2-01-risk-grid", size=(FULL, 3.0), kind="graph",
        alt="A grid of five columns for how bad, from a plaster to death, and five rows for how likely, from once in 1000 years to once in a week. Each field has "
            "the product of its two marks in small print. Nine numbered examples stand on it. A small cut, in the corner on the top left, and a gas leak in the night, in the corner "
            "on the bottom right, both have the product 5.")
def risk_grid(c):
    c.view(-2.65, 11.4, -1.55, 5.35)
    seat = {(b, li): i + 1 for i, (_, li, b) in enumerate(CASES)}
    assert len(seat) == 9 and [li * b for _, li, b in CASES] == [5, 4, 8, 6, 9, 6, 8, 10, 5]
    for li in range(1, 6):
        words(c, -0.12, li - 0.5, LIKELY[li - 1], size="footnotesize", pos="left")
        for b in range(1, 6):
            x, y = b - 1, li - 1
            c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=tint(HOT, max(0.35, 0.97 - 0.026 * li * b)), color="white", width=1.2)
            if (b, li) in seat:
                c.circle((x + 0.42, y + 0.56), 0.29, fill="white", color=HOT, width=1.3)
                c.text((x + 0.42, y + 0.56), str(seat[b, li]), gap=0, size="small")
            c.text((x + 0.83, y + 0.18), str(li * b), gap=0, size="scriptsize", color="ink")
    for b in range(5):
        for k, w in enumerate(BAD[b].split(" ", 1) if b != 0 else ("a", "plaster")):
            words(c, b + 0.5, -0.25 - 0.36 * k, w, size="scriptsize")
    words(c, 2.5, -1.12, "how bad", size="small", color=CALM)
    words(c, -1.35, 5.2, "how often: once", size="small", color=CALM)
    for i, (name, _, _) in enumerate(CASES):
        y = 4.6 - 0.54 * i
        c.circle((5.75, y), 0.23, fill="white", color=HOT, width=1.1)
        c.text((5.75, y), str(i + 1), gap=0, size="footnotesize")
        words(c, 6.05, y, name, size="small", pos="right")
