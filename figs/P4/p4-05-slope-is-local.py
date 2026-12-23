"""P4, Chapter 5, fig:war-slope-is-local. k = c T^10 exp(-40 kJ/RT), an invented case, with its tangents at 300 and at 400 K."""

from _p4_05 import COLD, LINE, WARM, WIDE, R, frame, math, page, text

from chb.figlib import figure

H = 2.7
E0, N = 40e3, 10
y = lambda x: -N * math.log(x) - E0 / R * x / 1e3 + N * math.log(3) + E0 / R * 3 / 1e3       # x = 1000/T, zero at 333 K
slope = lambda t: (E0 + N * R * t) / 1e3                                                     # noqa: E731, kJ/mol
assert [round(slope(t)) for t in (300, 400)] == [65, 73]


@figure("p4-05-slope-is-local", size=(WIDE, H), kind="graph",
        alt="The logarithm of the constant against 1/T from 1.5 to 4.5 per 1000 kelvin. The line bends a little and lies above both tangents. A steeper tangent touches it at 400 kelvin, left, with 73; a flatter "
            "one at 300 kelvin, right, with 65 kilojoules per mole.")
def local(c):
    page(c, WIDE, H)
    f = frame(c, (1.5, 4.6), (-13.5, 17.5), (0.9, 0.95, 8.9, 5.9))
    f.axes("1000/T", r"\ln k", r"\mathrm{K}^{-1}", "", xticks=(2, 3, 4), yticks=(), over=0.25)
    f.curve(y, 1.55, 4.5, color=LINE, width=1.8)
    for t, col, d, pos in ((400, WARM, 1.95, "above right"), (300, COLD, 1.8, "above right")):
        x, s = 1000 / t, -slope(t) / R
        a, b = max(1.55, x - d), min(4.5, x + d)
        c.segment(f(a, y(x) + s * (a - x)), f(b, y(x) + s * (b - x)), color=col, width=0.9, dash="dashed")
        c.circle(f(x, y(x)), 0.1, n=30, color=col, fill="white", width=1.2)
        text(c, *f(x, y(x)), f"{t} K: {slope(t):.0f} kJ/mol", col, pos, gap=6)
    text(c, 1.1, 1.25, "warm", WARM, "right", gap=0, size="footnotesize")
    text(c, 8.8, 5.75, "cold", COLD, "left", gap=0, size="footnotesize")
