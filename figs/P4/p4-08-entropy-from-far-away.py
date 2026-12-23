"""P4, Chapter 8, fig:pas-entropy-from-far-away. The line of Eyring drawn as far as 1/T = 0, with a band ten times too wide."""

from _p4_08 import FULL, GAS, INK, KB, PASS, PLANCK, R, SMALL, WAY, area, dots, frame, math, np, page, text

from chb.figlib import figure

H = 3.1
X = np.linspace(0, 3.48, 74)
MID, U = GAS.line(X / 1e3), GAS.u(X / 1e3)
ZERO = math.log(KB / PLANCK)
WIDER = 10
assert round(ZERO, 2) == 23.76 and round(R * U[0], 1) == 3.3


@figure("p4-08-entropy-from-far-away", size=(FULL, H), kind="graph",
        alt="The logarithm of k over T against 1000 over T from 0 to 3.7. Five points stand together at the far right. The line through them runs to the left edge, where it meets 24.75. "
            "A dashed line marks 23.76, an entropy of zero. The band around the line is thin at the points and wide at the left edge.")
def far(c):
    page(c, FULL, H)
    f = frame(c, (0, 3.75), (-18, 30), (1.1, 0.95, 11.2, 7.0))
    f.axes("1000/T", r"\ln(k/T)", r"\mathrm{K}^{-1}", "", xticks=(0, 1, 2, 3), yticks=(-10, 0, 10, 20, 30), over=0.25)
    area(c, f, [*zip(X, MID + WIDER * U, strict=True), *zip(X[::-1], (MID - WIDER * U)[::-1], strict=True)], WAY, 0.72)
    f.curve(lambda x: GAS.line(x / 1e3), 0, 3.48, color=WAY, width=1.5)
    dots(c, f, GAS.x * 1e3, GAS.y, INK, 1.9)
    c.segment(f(0, ZERO), f(1.55, ZERO), color="muted", width=0.9, dash="dashed")
    c.text(f(1.55, ZERO), r"$\Delta S^\ddagger = 0$ would be here", pos="right", gap=4, color="muted", size=SMALL)
    c.circle(f(0, MID[0]), 0.1, n=30, color=PASS, fill="white", width=1.4)
    c.arrow((3.6, 6.75), f(0, MID[0]) + (0.14, 0.02), color=PASS, width=1.0)
    text(c, 3.65, 6.75, r"the line meets the axis at 24.75: $\Delta S^\ddagger = 8 \pm 3$ J/(K mol)", PASS, "right", gap=2)
    text(c, *f(3.0, -14.5), "all that was measured", INK, "left", gap=8, size=SMALL)
    c.path([f(2.9, -17), f(3.42, -17), f(3.42, -9.8), f(2.9, -9.8)], closed=True, color=INK, width=0.8)
    text(c, *f(0.35, -4), "band: ten times too wide", WAY, "right", gap=0, size=SMALL)
