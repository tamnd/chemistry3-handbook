"""F6, Chapter 11, fig:irb-problem-line. The plate of a coin with three strong lines and a weak one."""

from _f6_11 import FULL, GREY, INK, K, figure, page, rect, say

LINES = ((K[28], 2.4, INK), (K[29], 4.6, INK), (K[30], 2.4, INK), (1.402, 0.8, "#6B7280"))


@figure("f6-11-problem-new-line", size=(FULL, 1.45), aspect="auto", kind="spectrum",
        alt="A light plate over a scale of wavelength from 1.35 to 1.70 angstrom. Four dark lines stand on it: at 1.662, at 1.549, which is the strongest, at 1.445, and a thin one at 1.402.")
def plate(c):
    page(c, FULL, 1.45)
    x = lambda w: 0.6 + (w - 1.35) * 12.2 / 0.35
    rect(c, x(1.35), 1.2, x(1.70), 2.85, INK, "#F3F4F6", 0.9)
    for w, width, col in LINES:
        c.segment((x(w), 1.22), (x(w), 2.83), color=col, width=width)
        say(c, x(w), 3.2, f"{w:.3f}")
    for k in range(8):
        w = 1.35 + 0.05 * k
        c.segment((x(w), 1.1), (x(w), 1.2), color=GREY, width=1.0)
        say(c, x(w), 0.82, f"{w:.2f}", color=GREY)
    say(c, 6.7, 0.3, r"wavelength in \AA", color=GREY)
