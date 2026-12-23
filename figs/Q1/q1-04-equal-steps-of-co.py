"""Q1, Chapter 4, fig:vib-equal-steps-of-co. The first eight lines of CO from data/Q1/co-lines, with their strengths at 300 K, computed."""

from _q1_04 import FULL, KB, KINETIC, LINES, SQUARE, TOTAL, H as PLANCK, frame, math, page, text

from chb.figlib import figure

H = 2.8


def strength(j, mhz):
    """The strength of the line from j to j + 1 at 300 K, up to one factor: frequency times J + 1 times the difference of two chances."""
    low = sum(f for u, f in LINES if u <= j) * 1e6 * PLANCK / (KB * 300)
    step = mhz * 1e6 * PLANCK / (KB * 300)
    return mhz * (j + 1) * math.exp(-low) * (1 - math.exp(-step))


POWER = [strength(u - 1, f) for u, f in LINES[:8]]
GAPS = [b[1] - a[1] for a, b in zip(LINES[:8], LINES[1:8])]
assert max(GAPS) - min(GAPS) < 130 and round(GAPS[0]) == 115267


@figure("q1-04-equal-steps-of-co", size=(FULL, H), kind="spectrum",
        alt="Eight upright lines at equal distances over a scale of frequency from 0 to 1,000 gigahertz, the first at 115.3 and the last at 921.8. They get higher from left to right. A small mark between two lines says 115 gigahertz.")
def fence(c):
    page(c, FULL, H)
    f = frame(c, (0, 1000), (0, 1.12), (0.9, 0.95, 12.3, 5.95))
    f.axes(r"\mathrm{frequency}", r"\mathrm{strength}", r"\mathrm{GHz}", xticks=(0, 200, 400, 600, 800, 1000), yticks=(), grid=False, over=(0.1, 0.25))
    for (u, mhz), p in zip(LINES[:8], POWER):
        y = p / max(POWER)
        c.segment(f(mhz / 1000, 0), f(mhz / 1000, y), color=TOTAL, width=2.2)
        text(c, *f(mhz / 1000, y), f"{u - 1}→{u}", SQUARE, "above", gap=3)
    a, b = LINES[0][1] / 1000, LINES[1][1] / 1000
    c.arrow(f(a, 0.55), f(b, 0.55), color=KINETIC, width=1.0, both=True)
    c.segment(f(a, 0.13), f(a, 0.6), color=KINETIC, width=0.4, dash="dashed")
    c.segment(f(b, 0.2), f(b, 0.6), color=KINETIC, width=0.4, dash="dashed")
    text(c, *f((a + b) / 2, 0.55), "115 GHz", KINETIC, "above", gap=4)
    text(c, *f(330, 1.0), "from $J$ to $J + 1$", SQUARE)
