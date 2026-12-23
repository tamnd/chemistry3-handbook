"""P4, Chapter 3, fig:hon-tied-numbers. The ellipse of k and the end for run 26."""

from _p4_03 import FORWARD, HIDDEN, K2, K3, NOTE3, R3, START, WIDE, frame, math, np, page, tint

from chb.figlib import FILL, figure

E, UE, UK = float(NOTE3.b[0]), float(NOTE3.u[0]), float(NOTE3.u[2])
SLOPE = R3 * UK / UE
assert f"{E:.2f} {UE:.3f}" == "330.17 0.337" and f"{K3 + SLOPE * (START - E):.4f}" == f"{K2:.4f}" == "0.0914"


@figure("p4-03-tied-numbers", size=(WIDE, 2.8), kind="graph",
        alt="A map with the end E across and k upwards. A thin ellipse leans from the upper left to the lower right around a cross at 330.2 and 0.0923. "
            "Dashed lines show its shadow on both axes. A square on its long direction, at 331.3 and 0.0914, lies outside the ellipse.")
def tied(c):
    page(c, WIDE, 2.8)
    f = frame(c, (329, 332), (0.0908, 0.0932), (1.5, 0.95, 9.2, 6.3))
    f.axes("E", "k", "mmHg", "1/min", xticks=(329, 330, 331, 332), yticks=(0.091, 0.092, 0.093), yticklabels=("0.091", "0.092", "0.093"), over=0.25)
    a = np.linspace(0, 2 * math.pi, 181)
    x = E + UE * np.cos(a)
    y = K3 + UK * (R3 * np.cos(a) + math.sqrt(1 - R3 ** 2) * np.sin(a))
    c.path([tuple(p) for p in f.pts(x, y)], closed=True, color=HIDDEN, width=1.1, fill=tint(HIDDEN, 0.7), layer=FILL)
    c.segment(f(329.35, K3 + SLOPE * (329.35 - E)), f(331.8, K3 + SLOPE * (331.8 - E)), color="muted", width=0.7, dash="dashed")
    for s in (-1, 1):
        c.helper(f(E + s * UE, 0.0908), f(E + s * UE, K3 + s * R3 * UK))
        c.helper(f(329, K3 + s * UK), f(E + s * R3 * UE, K3 + s * UK))
    px, py = f(E, K3)
    c.segment((px - 0.12, py), (px + 0.12, py), width=1.4)
    c.segment((px, py - 0.12), (px, py + 0.12), width=1.4)
    qx, qy = f(START, K2)
    c.path([(qx - 0.1, qy - 0.1), (qx + 0.1, qy - 0.1), (qx + 0.1, qy + 0.1), (qx - 0.1, qy + 0.1)], closed=True, color=FORWARD, width=1.0,
           fill=FORWARD)
    c.text((qx + 0.2, qy + 0.2), "end of the paper", pos="right", gap=0, color=FORWARD)
    c.text((px + 0.35, py + 0.45), "free end", pos="right", gap=0, color=HIDDEN)
