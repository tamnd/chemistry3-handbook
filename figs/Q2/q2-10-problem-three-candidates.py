"""Q2, Chapter 10, fig:irn-three-candidates. One measured line and the computed line of three candidates."""

from _q2_10 import FULL, HYBRID, SMALL, carbon, computed, page, shift_line, words

from chb.figlib import figure


@figure("q2-10-problem-three-candidates", size=(FULL, 1.9), kind="graph",
        alt="A scale of carbon shifts from 70 to 0. The measured line stands at 50.41. Three rings show the computed lines of methanol, dimethyl ether and ethane; ethane "
            "lies far away near 7.")
def fig(c):
    page(c, FULL, 1.9)
    a, b = shift_line()

    def x(v):
        return 1.0 + 12.0 * (80 - v) / 80
    c.segment((1.0, 1.35), (13.0, 1.35), width=0.9)
    for t in range(0, 81, 10):
        c.segment((x(t), 1.35), (x(t), 1.25), width=0.8)
        words(c, x(t), 0.98, str(t), size=SMALL)
    words(c, 7.0, 0.4, "carbon shift / ppm")
    c.segment((x(50.41), 1.35), (x(50.41), 3.9), width=2.2)
    words(c, x(50.41), 4.2, "measured, 50.41")
    for m, name, y in (("methanol", "methanol", 2.0), ("dimethyl-ether", "dimethyl ether", 2.75), ("ethane", "ethane", 2.0)):
        v = a - b * carbon(m)["CH3"]
        computed(c, [(x(v), y)], color=HYBRID)
        words(c, x(v) + (-0.2 if v > 50.41 else 0.2), y, f"{name}, {v:.1f}", pos="left" if v > 50.41 else "right", color=HYBRID, size=SMALL)
