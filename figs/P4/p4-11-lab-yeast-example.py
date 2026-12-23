"""P4, Chapter 11, fig:hel-lab-yeast-example. The invented readings of the lab, their slopes, and the slopes against the peroxide."""

from _p4_11 import BACK, FORMED, FORWARD, FULL, GREY, HIDDEN, USED, frame, np, page, rings

from chb.figlib import figure

T = np.arange(10, 91, 10)
MASS = ((96.39, 96.38, 96.36, 96.34, 96.33, 96.32, 96.30, 96.29, 96.26), (95.79, 95.78, 95.77, 95.76, 95.75, 95.74, 95.73, 95.72, 95.71),
        (96.89, 96.89, 96.88, 96.87, 96.86, 96.86, 96.85, 96.84, 96.84), (95.50, 95.49, 95.49, 95.49, 95.48, 95.48, 95.48, 95.47, 95.46))
SEEN = ((0.63, 1.50), (0.30, 1.00), (0.14, 0.71), (0.072, 0.32))
TOP, HALF = 2.4, 0.40
LOST = [1000 * (m[0] - np.array(m)) for m in MASS]
FITS = [np.polyfit(T[:7], y[:7], 1) for y in LOST]
assert [round(float(m), 2) for m, _ in FITS] == [r for _, r in SEEN]
INKS = (FORWARD, BACK, HIDDEN, FORMED)


@figure("p4-11-lab-yeast-example", size=(FULL, 2.75), kind="graph",
        alt="Two graphs with open rings, which are invented readings. Left, the mass lost in milligrams from second 10 to second 90 for four cups, with "
            "a straight line for each: cup 1 loses the most. Right, the four slopes against the peroxide. A curve bends through them. A dashed "
            "straight line from zero through the last cup goes far higher.")
def example(c):
    page(c, FULL, 2.75)
    f = frame(c, (0, 90), (0, 140), (1.2, 1.05, 5.6, 5.8))
    f.axes("t", "\\text{lost}", "s", "mg", xticks=(0, 30, 60, 90), yticks=(0, 50, 100), over=0.25)
    for i, (y, (m, b), colour) in enumerate(zip(LOST, FITS, INKS, strict=True)):
        f.curve((np.array([10, 90]), m * np.array([10, 90]) + b), color=colour, width=1.2)
        rings(c, f, T, y, color=colour, r=1.6)
        c.text(f(90, m * 90 + b), f"cup {i + 1}", pos="right", gap=6, color=colour)
    g = frame(c, (0, 0.8), (0, 2), (8.6, 1.05, 12.1, 5.8))
    g.axes("[\\mathrm{S}]", "r", "mol/L", "mg/s", xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(0, 0.5, 1, 1.5, 2), over=0.25)
    m = SEEN[3][1] / SEEN[3][0]
    g.curve((np.array([0, 2 / m]), np.array([0, 2.0])), color=GREY, dash="dashed")
    g.curve(lambda s: TOP * s / (HALF + s), 0, 0.8, color=USED)
    for (s, r), colour in zip(SEEN, INKS, strict=True):
        rings(c, g, [s], [r], color=colour, r=2.0)
    c.text(g(0.44, 1.75), "twice as fast?", pos="right", gap=6, color=GREY)
    c.text((8.7, 6.65), "invented", pos="left", gap=0, color="muted")
