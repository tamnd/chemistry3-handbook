"""P4, Chapter 4, fig:ste-ring-with-dials. The still picture of interactive/ring-with-dials: five dials, the sixth constant, the streams."""

from _p4_04 import BACK, FORWARD, FULL, GREY, card, np, page, stream, tint

from chb.figlib import figure

AB, BA, BC, CB, CA = 0.80, 0.20, 0.30, 0.60, 0.10      # 1/s, invented, as in ex:ste-ring
AC = AB * BC * CA / (BA * CB)
A, B, C = (v / (1 + AB / BA * (1 + BC / CB)) for v in (1, AB / BA, AB / BA * BC / CB))
assert abs(AC - 0.20) < 1e-12 and [round(v / A, 9) for v in (B, C)] == [4, 2]
assert max(abs(A * AB - B * BA), abs(B * BC - C * CB), abs(C * CA - A * AC)) < 1e-12


def along(p, q, side, cut=0.55):
    p, q = np.array(p), np.array(q)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]]) * side
    return p + cut * u + n, q - cut * u + n


@figure("p4-04-ring-with-dials", size=(FULL, 2.5), kind="mechanism",
        alt="Left five dials: A to B 0.80, B to A 0.20, B to C 0.30, C to B 0.60, C to A 0.10. Under them the sixth constant, A to C, computed as 0.20. Right the ring at rest with 14 percent A, 57 percent B and 29 percent C. "
            "Each side has two arrows of the same width, the widest between B and C.")
def dials(c):
    page(c, FULL, 2.5)
    for i, (n, v, color) in enumerate((("AB", AB, FORWARD), ("BA", BA, BACK), ("BC", BC, FORWARD), ("CB", CB, BACK), ("CA", CA, FORWARD))):
        y = 5.7 - 0.78 * i
        c.label((0.2, y), rf"k_\mathrm{{{n}}}", pos="right", gap=0, color=color)
        c.segment((1.2, y), (4.6, y), color="muted", width=1.6)
        c.circle((1.2 + 3.4 * v, y), 0.13, n=24, color=color, width=0.8, fill=color)
        c.text((5.0, y), f"{v:.2f}", pos="right", gap=0)
    card(c, 0.1, 0.9, 6.0, 1.95, GREY, tint("#F59E0B", 0.8))
    c.label((0.3, 1.43), r"k_\mathrm{AC} = 0.20\ \text{per second}", pos="right", gap=0)
    c.text((0.3, 0.45), "computed: the ring demands it", pos="right", gap=0, color="muted")
    a, b, d = (10.0, 5.1), (12.2, 1.75), (7.8, 1.75)
    for p, q, w in ((a, b, A * AB), (b, d, B * BC), (d, a, C * CA)):
        s = 1.6 * w
        stream(c, *along(p, q, 0.1 + s / 2 + 0.06), s, FORWARD)
        stream(c, *along(q, p, 0.1 + s / 2 + 0.06), s, BACK)
    for p, n, v in ((a, "A", A), (b, "B", B), (d, "C", C)):
        c.circle(p, 0.42, n=48, width=1.0, color=GREY, fill="white")
        c.label(p, rf"\mathrm{{{n}}}", pos="center")
        off = {"A": (0, 0.75), "B": (0.2, -0.8), "C": (-0.2, -0.8)}[n]
        c.label((p[0] + off[0], p[1] + off[1]), rf"{100 * v:.0f}\,\%", pos="center")
