"""A2, Chapter 5, fig:ifr-summary-reading-order. The four steps with a question under each, over the curve of the measured ketone on a ring."""

from _a2_05 import FULL, INFRARED, WIDTH, Curve, page, record, text, tint

from chb.figlib import figure

H = 3.3
STEPS = (("1", "the middle", ("Is there a", "C=O?"), 1820, 1650), ("2", "the left end", ("O-H, N-H?", "C-H on both sides", "of 3000?"), 3700, 2500),
         ("3", "the empty places", ("What is missing,", "and would it", "be loud?"), 2300, 2000), ("4", "the forest", ("Is it the same", "substance as", "in the file?"), 1500, 600))


@figure("a2-05-summary-reading-order", size=(FULL, H), kind="drawing",
        alt="A curve with four numbered places: 1 on the middle, 2 on the left end, 3 on the empty place near 2200, 4 on the forest. Below, four boxes in this order, with the question of each step.")
def order(c):
    page(c, FULL, H)
    s = Curve(c, (0.3, WIDTH - 0.3, 4.5, 7.4), record("ketone-on-ring-712450"), 4000, 600)
    w, gap = 3.05, 0.22
    for k, (n, name, words, a, b) in enumerate(STEPS):
        ink = INFRARED if k == 0 else "ink"
        m = (s.x(a) + s.x(b)) / 2
        c.segment((s.x(a) + 0.04, 7.62), (s.x(b) - 0.04, 7.62), color=ink, width=2.4)
        text(c, m, 8.0, n, size="normalsize", color=ink)
        x = 0.3 + k * (w + gap)
        c.rounded_rect(x, 0.3, x + w, 3.9, 0.12, color=ink, width=1.4 if k == 0 else 0.8, fill=tint(INFRARED, 0.88) if k == 0 else tint("#6B7280", 0.93))
        text(c, x + w / 2, 3.45, f"{n}. {name}", size="small", color=ink)
        for j, line in enumerate(words):
            text(c, x + w / 2, 2.55 - 0.55 * j, line)
        if k < 3:
            c.arrow((x + w + 0.02, 2.0), (x + w + gap - 0.02, 2.0), width=0.9)
