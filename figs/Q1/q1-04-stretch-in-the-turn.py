"""Q1, Chapter 4, fig:vib-stretch-in-the-turn. The same eight values against the square of J + 1, with the straight line of least squares."""

from _q1_04 import GREY, INK, KINETIC, LINES, MOST, TOTAL, frame, np, page, text

from chb.figlib import figure

H = 2.7
X = np.array([u * u for u, _ in LINES[:8]], float)
Y = np.array([f / u for u, f in LINES[:8]])
SLOPE, START = np.polyfit(X, Y - 115000, 1)
START += 115000
assert round(START, 3) == 115271.936 and round(SLOPE, 5) == -0.73395 and abs(Y - START - SLOPE * X).max() < 0.001


@figure("q1-04-stretch-in-the-turn", size=(MOST, H), kind="graph",
        alt="The eight values against the squares 1, 4, 9 and so on to 64. All lie on one straight line that starts at 115,271.94 megahertz and falls by 0.734 for each unit.")
def straight(c):
    page(c, MOST, H)
    f = frame(c, (0, 70), (115215, 115282), (2.0, 0.95, 10.8, 5.85))
    f.axes("(J+1)^2", r"\nu/(J+1)", "", r"\mathrm{MHz}", xticks=(0, 10, 20, 30, 40, 50, 60, 70), yticks=(115220, 115240, 115260, 115280), yticklabels=["115{,}220", "115{,}240", "115{,}260", "115{,}280"], over=(0.15, 0.25))
    c.segment(f(0, START), f(70, START + 70 * SLOPE), color=GREY, width=1.3)
    for x, y in zip(X, Y):
        c.circle(f(x, y), 0.09, n=30, color=TOTAL, fill=TOTAL)
    c.circle(f(0, START), 0.11, n=30, color=KINETIC, fill="white", width=1.4)
    text(c, *f(3.0, START + 3.6), "start: length of the bond", KINETIC, "right", gap=2)
    a, b = 28, 44
    c.path([f(a, START + SLOPE * a), f(b, START + SLOPE * a), f(b, START + SLOPE * b)], color=INK, width=0.8, dash="dashed")
    text(c, *f(b, START + SLOPE * (a + b) / 2), "slope: stiffness", INK, "right", gap=4)
