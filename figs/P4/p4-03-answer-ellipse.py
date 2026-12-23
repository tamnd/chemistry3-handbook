"""P4, Chapter 3, fig:hon-answer-ellipse. Box, ellipse and slant for k = 0.080 and the end 40 with the correlation -0.9."""

from _p4_03 import FORWARD, HIDDEN, WIDE, frame, math, np, page, tint

from chb.figlib import FILL, figure

K, UK, E, UE, R = 0.080, 0.004, 40.0, 2.0, -0.9
assert f"{K + R * UK / UE * 2:.4f}" == "0.0764"


@figure("p4-03-answer-ellipse", size=(WIDE, 2.6), kind="graph",
        alt="A map with the end across and k upwards. A box from 38 to 42 and from 0.076 to 0.084 holds a thin ellipse that touches its four sides and leans "
            "to the left. A line through its middle meets the end 42 at 0.0764, marked with a dot.")
def answer(c):
    page(c, WIDE, 2.6)
    f = frame(c, (37, 43), (0.0745, 0.0855), (1.5, 0.95, 9.0, 5.8))
    f.axes("E", "k", "", "1/min", xticks=(38, 40, 42), yticks=(0.076, 0.080, 0.084), yticklabels=("0.076", "0.080", "0.084"), over=0.2)
    c.path([f(E - UE, K - UK), f(E + UE, K - UK), f(E + UE, K + UK), f(E - UE, K + UK)], closed=True, color="muted", width=0.8)
    a = np.linspace(0, 2 * math.pi, 181)
    c.path([tuple(p) for p in f.pts(E + UE * np.cos(a), K + UK * (R * np.cos(a) + math.sqrt(1 - R * R) * np.sin(a)))], closed=True, color=HIDDEN,
           width=1.1, fill=tint(HIDDEN, 0.7), layer=FILL)
    s = R * UK / UE
    c.segment(f(37.3, K + s * (37.3 - E)), f(42.7, K + s * (42.7 - E)), color=FORWARD, width=1.0)
    f.point(42, K + 2 * s, color=FORWARD, r=2.4)
    c.label(f(42, K + 2 * s), "0.0764", pos="right", gap=6, color=FORWARD)
