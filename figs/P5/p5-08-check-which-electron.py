"""P5, Chapter 8, fig:fcp-check-which. Three invented rows; in each another electron leaves."""

from _p5_08 import FULL, LOST, Frame, axes, figure, page, say, says, weight

WIDE, H = 0.95 * FULL, 2.75


@figure("p5-08-check-which-electron", size=(WIDE, H), kind="spectrum",
        alt="Three invented rows of bands on one scale of energy. A: one strong band and a tiny second one, with a step of 1,950 per centimetre. B: a long row of about eight bands with a step of 1,500, the third and fourth are the strongest. C: a strong band, a second of half its height and a small third, with a step of 2,250.")
def draw(c):
    page(c, WIDE, H)
    f = Frame(c, (0, 40000), (0, 1), (0.5, 1.2, 12.4, 5.9))
    axes(c, f, (0, 10000, 20000, 30000, 40000), left=False)
    for name, begin, step, mean in (("A", 1500, 1950, 0.04), ("B", 11500, 1500, 3), ("C", 31500, 2250, 0.5)):
        top = max(weight(v, mean) for v in range(9))
        for v in range(9):
            h = weight(v, mean) / top * (0.8 if name != "B" else 0.6)
            if h > 0.015:
                c.segment(f(begin + v * step, 0), f(begin + v * step, h), color=LOST, width=2.6)
        x = {"A": 2500, "B": 16000, "C": 33800}[name]
        say(c, float(f(x, 0)[0]), 6.55, f"band {name}", pos="center")
        say(c, float(f(x, 0)[0]), 6.1, f"step {step:,} cm⁻¹", pos="center", color="mutedtext", size="footnotesize")
    say(c, 0.5, 0.35, "energy above a chosen zero in cm⁻¹", color="mutedtext")
    says(c, 12.4, 0.35, "invented")
