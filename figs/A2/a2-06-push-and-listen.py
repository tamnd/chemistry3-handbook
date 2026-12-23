"""A2, Chapter 6, fig:cnm-push. Push, ringing, computer and lines. The ringing is computed as two dying waves of invented frequencies
(9 and 14 turns in the window), and the lines are its Fourier transform."""

import numpy as np
from _a2 import CARBON, GREY, page, tint
from _a2_06 import lines, words

from chb.figlib import FULL, figure

H = 1.95
F, SHARE, LIFE = (9.0, 14.0), (1.0, 0.7), 0.35
T = np.linspace(0, 1, 1200)
RING = sum(s * np.cos(2 * np.pi * f * T) for f, s in zip(F, SHARE, strict=True)) * np.exp(-T / LIFE)
V = np.linspace(4, 19, 500)
LINES = np.array([np.trapezoid(RING * np.cos(2 * np.pi * v * T), T) for v in V])
_top = [V[i] for i in range(1, 499) if LINES[i] > LINES[i - 1] and LINES[i] > LINES[i + 1] and LINES[i] > 0.3 * LINES.max()]
assert len(_top) == 2 and all(abs(a - b) < 0.1 for a, b in zip(_top, F, strict=True))


@figure("a2-06-push-and-listen", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four pictures in a row with arrows between them. A short burst of a wave, the push. A wave with two frequencies that dies away, the ringing. A box, the computer. Two lines, the spectrum.")
def push(c):
    page(c, FULL, H)
    w, y0, y1 = 2.75, 1.35, 4.65
    x = [0.1 + k * (w + 0.753) for k in range(4)]
    for k, name in enumerate((("the push", "a short wave"), ("the ringing", "two notes at once"), ("the computer", "takes them apart"), ("the lines", "one for each note"))):
        c.rounded_rect(x[k], y0, x[k] + w, y1, 0.1, color=GREY, width=0.7, fill=tint(GREY, 0.96))
        lines(c, x[k] + w / 2, 0.85, name)
        if k:
            c.arrow((x[k] - 0.68, 3.0), (x[k] - 0.08, 3.0), width=1.2)
    m = 3.0
    t = np.linspace(0, 1, 200)
    c.path([(x[0] + 0.2, m), (x[0] + 0.9, m)] + [(x[0] + 0.9 + 0.95 * a, m + 1.1 * np.sin(2 * np.pi * 6 * a)) for a in t] + [(x[0] + 1.85, m), (x[0] + w - 0.2, m)], width=1.1)
    c.path([(x[1] + 0.15 + (w - 0.3) * a, m + 0.85 * b) for a, b in zip(T, RING, strict=True)], color=CARBON, width=1.0)
    c.rounded_rect(x[2] + 0.45, 2.3, x[2] + w - 0.45, 4.1, 0.1, width=1.2, fill="white")
    c.path([(x[2] + 0.9, 1.8), (x[2] + w - 0.9, 1.8)], width=1.6)
    c.segment((x[2] + w / 2, 1.8), (x[2] + w / 2, 2.3), width=1.6)
    words(c, x[2] + w / 2, 3.2, r"$\int$ \quad $\sum$")
    c.path([(x[3] + 0.15 + (w - 0.3) * (19 - v) / 15, 1.75 + 2.4 * h / LINES.max()) for v, h in zip(V, LINES, strict=True)], color=CARBON, width=1.1)
