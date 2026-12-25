"""E2, Chapter 6: two planets in the same light, one dark and one bright."""

from _e2_06 import FULL, INK, RAY, SUN, figure, flow, page, words

H = 1.95


@figure("e2-06-check-balance", size=(FULL, H), kind="drawing",
        alt="Two balls beside each other. The left one, A, is dark grey: a wide yellow arrow brings light, and a narrow arrow takes 30 percent back. The right one, B, is nearly white: an arrow of the same width brings light, and a wider one takes 60 percent back.")
def draw(c):
    page(c, FULL, H)
    for x, name, fill, back in ((1.15, "A", "#6B7280", 0.3), (8.05, "B", "#F3F4F6", 0.6)):
        c.circle((x + 3.9, 2.7), 1.25, color=INK, fill=fill, width=1.4)
        words(c, x + 3.9, 2.7, r"\large " + name, "white" if name == "A" else INK)
        flow(c, (x - 0.85, 3.4), (x + 2.6, 3.0), 1.0, color=RAY)
        flow(c, (x + 2.6, 1.95), (x + 0.35, 1.2), back, color=RAY, source=False)
        words(c, x - 0.8, 4.55, "the same light", SUN, pos="right")
        words(c, x + 1.0, 0.45, f"{100 * back:.0f} percent goes back", SUN)
