"""P4, Chapter 8, fig:pas-stretch-while-you-push. The still picture of interactive/stretch-while-you-push: a point on the way and its three atoms."""

from _p4_08 import FORMED, FULL, INK, PASS, SMALL, USED, WAY, WAY_A, WAY_B, ball, bar, bond, frame, on_the_way, page, text, the_map

from chb.figlib import figure

H = 2.6
POINT = -40.9
A, B, E = on_the_way(POINT)
assert (round(A), round(B, 1), round(E)) == (130, 77.4, 27)
CM_PM = 1 / 42


@figure("p4-08-stretch-while-you-push", size=(FULL, H), kind="map",
        alt="Left, the map with the best way and a point on it. Right, the three atoms of this point: a is 130 picometres and b is 77. A bar shows the energy, 27 kilojoules per mole, below a line "
            "for the pass at 41.6.")
def push(c):
    page(c, FULL, H)
    f = frame(c, (50, 230), (50, 230), (0.95, 0.95, 5.6, 5.6))
    f.axes("a", "", r"\mathrm{pm}", "", xticks=(50, 100, 150, 200), yticks=(50, 100, 150, 200), grid=False, over=0.15)
    c.label((0.95, 6.05), r"b\;(\mathrm{pm})", pos="center")
    the_map(c, f, (10, 25, 40, 60, 100, 200, 300, 400), 60)
    on = (WAY_A < 229) & (WAY_B < 229)
    c.path([f(a, b) for a, b in zip(WAY_A[on], WAY_B[on], strict=True)], color=WAY, width=2.0)
    c.circle(f(93, 93), 0.1, n=30, color=PASS, fill="white", width=1.3)
    c.circle(f(A, B), 0.13, n=30, color=INK, fill=INK)
    x1, y = 11.1, 5.0
    x0, x2 = x1 - A * CM_PM, x1 + B * CM_PM
    bond(c, x0, x1, y, FORMED, "dashed", 2.4)
    bond(c, x1, x2, y, USED, "solid", 2.4)
    for x in (x0, x1, x2):
        ball(c, x, y, 0.36)
    for p, q, v, k, n in ((x0, x1, A, FORMED, "a"), (x1, x2, B, USED, "b")):
        c.arrow((p, y - 0.65), (q, y - 0.65), color=k, width=0.8, both=True)
        text(c, (p + q) / 2, y - 1.0, rf"${n} = {v:.0f}$ pm", k, size=SMALL)
    lo, tall = 1.0, 0.052
    c.segment((8.6, lo), (12.9, lo), color=INK, width=0.8)
    bar(c, 9.6, lo, 0.7, E * tall, WAY)
    c.text((9.95, lo + E * tall / 2), rf"energy {E:.0f} kJ/mol", pos="right", gap=5, color=WAY)
    c.segment((8.6, lo + 41.6 * tall), (12.9, lo + 41.6 * tall), color=PASS, width=1.0, dash="dashed")
    c.text((12.9, lo + 41.6 * tall), "the pass, 41.6", pos="below left", gap=3, color=PASS, size=SMALL)
