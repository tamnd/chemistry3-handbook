"""B2, Chapter 4, fig:nad-three-views. What you see, what the particles do, what we write."""

import math

from _b2_04 import CARBON, ELECTRON, GREY, SMALL, bend, card, lines, np, page, pair, rect, ring, say, tint
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-04-three-views-340", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a clear box of liquid with a ray through it, and a screen on which a line falls. What the particles do: the "
            "ring of NADH with a hydrogen and a blue pair of electrons, and an arrow to the middle carbon atom of pyruvate. What we write: pyruvate "
            "plus NADH plus a hydrogen ion give lactate plus NAD plus.")
def draw(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.3, "what you see"), (4.5, 8.95, "what the particles do"), (9.15, 13.3, "what we write")):
        card(c, x0, 0.3, x1, 5.95)
        say(c, (x0 + x1) / 2, 6.35, t, color="mutedtext")
    rect(c, 0.9, 3.75, 1.7, 4.9, tint("#0E7490", 0.85))
    c.path([(0.9, 5.4), (0.9, 3.75), (1.7, 3.75), (1.7, 5.4)], width=1.4)
    c.arrow((0.35, 4.35), (0.88, 4.35), color="#7C3AED", width=1.6)
    c.arrow((1.72, 4.35), (2.5, 4.35), color="#7C3AED", width=0.8)
    c.rounded_rect(2.55, 3.95, 3.95, 4.8, 0.1, color=GREY, width=1.1, fill=tint(GREY, 0.85))
    say(c, 3.25, 4.38, "0.31")
    say(c, 1.3, 3.4, "NADH", size=SMALL)
    c.arrow((0.8, 0.95), (0.8, 2.85), width=0.8)
    c.arrow((0.8, 0.95), (3.95, 0.95), width=0.8)
    say(c, 2.4, 0.6, "time", color="mutedtext", size=SMALL)
    t = np.linspace(0, 1, 40)
    c.path([(0.85, 2.55), (1.2, 2.55), *[(1.2 + 2.6 * u, 1.1 + 1.45 * math.exp(-2.6 * u)) for u in t]], color=ELECTRON, width=1.8)
    say(c, 2.6, 2.4, "light at 340 nm", size=SMALL)
    ring(c, 5.75, 4.05, 0.62, full=True)
    say(c, 5.75, 4.05, "ring")
    top = (5.75, 4.67)
    h = (6.35, 5.15)
    c.segment(top, h, width=1.2)
    c.circle(h, 0.2, fill="white", width=1.0)
    say(c, *h, "H", size=SMALL)
    pair(c, top, h, 0.4, 0.24)
    say(c, 5.6, 3.05, "NADH")
    goal = (7.75, 3.3)
    bend(c, (6.62, 5.12), (7.75, 3.62), 0.45, ELECTRON, 1.5)
    c.circle(goal, 0.24, fill=CARBON, color=CARBON)
    for q in ((7.1, 2.75), (8.45, 2.75)):
        c.segment(goal, q, width=1.2)
        c.circle(q, 0.2, fill=CARBON, color=CARBON)
    say(c, 7.75, 2.2, "pyruvate")
    lines(c, 6.72, 1.35, ("the hydrogen moves", "with both electrons"), color=ELECTRON)
    lines(c, 11.22, 4.95, ("pyruvate", r"$+$ NADH", r"$+\ \mathrm{H^+}$"), line=0.55)
    c.arrow((11.22, 3.45), (11.22, 2.65), width=1.2)
    lines(c, 11.22, 2.2, ("lactate", r"$+\ \mathrm{NAD^+}$"), line=0.55)
