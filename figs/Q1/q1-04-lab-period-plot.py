"""Q1, Chapter 4, fig:vib-lab-period-plot. The expected line of the lab for an invented chain of 12 N/m and 12 g that swing with the salt."""

from _q1_04 import INK, KINETIC, NEAR, TOTAL, WALL, frame, math, page, text

from chb.figlib import figure

H = 2.8
K, EXTRA = 12.0, 0.012
square = lambda g: 4 * math.pi ** 2 * (g / 1000 + EXTRA) / K       # s^2 for g grams of salt
LOADS = (50, 100, 150, 200)
assert [round(10 * math.sqrt(square(g)), 1) for g in LOADS] == [4.5, 6.1, 7.3, 8.4] and abs(square(200) - square(50) - 0.4935) < 1e-3


@figure("q1-04-lab-period-plot", size=(NEAR, H), kind="graph",
        alt="The square of the time of one swing against the mass of the salt. Four points at 50, 100, 150 and 200 grams lie on a straight line at 0.20, 0.37, 0.53 and 0.70 square seconds. Carried on to the left the line cuts the "
            "axis at minus 12 grams.")
def period(c):
    page(c, NEAR, H)
    f = frame(c, (-30, 220), (0, 0.8), (1.0, 0.95, 10.1, 6.0))
    f.axes(r"\mathrm{salt}", "T^2", r"\mathrm{g}", r"\mathrm{s^2}", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=(0.15, 0.25))
    c.segment(f(0, 0), f(0, 0.8), color=WALL, width=0.7)
    c.segment(f(0, square(0)), f(218, square(218)), color=TOTAL, width=1.6)
    c.segment(f(-1000 * EXTRA, 0), f(0, square(0)), color=TOTAL, width=1.6, dash="dashed")
    for g in LOADS:
        c.circle(f(g, square(g)), 0.1, n=30, color=TOTAL, fill="white", width=1.5)
        text(c, *f(g, square(g)), f"{10 * math.sqrt(square(g)):.1f} s", INK, "above left", gap=4)
    c.circle(f(-1000 * EXTRA, 0), 0.1, n=30, color=KINETIC, fill=KINETIC)
    text(c, *f(14, 0.04), "−12 g", KINETIC, "right", gap=0)
    c.segment(f(12, 0.04), f(-9, 0.008), color=KINETIC, width=0.6)
    text(c, *f(215, 0.17), "beside the points:", INK, "left", gap=0)
    text(c, *f(215, 0.1), "time of ten swings", INK, "left", gap=0)
