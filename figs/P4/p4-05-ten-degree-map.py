"""P4, Chapter 5, fig:war-ten-degree-map. The factor for ten degrees against the activation energy at three temperatures."""

from _p4_05 import COLD, GREY, READY, WARM, WIDE, ZERO, R, factor, frame, math, page, text

from chb.figlib import figure

H = 2.9
CASES = ((0, 10, COLD), (25, 35, READY), (200, 210, WARM))
two = lambda a, b: math.log(2) * R / (1 / (a + ZERO) - 1 / (b + ZERO)) / 1e3          # noqa: E731
assert [round(two(a, b)) for a, b, _ in CASES] == [45, 53, 132]


@figure("p4-05-ten-degree-map", size=(WIDE, H), kind="graph",
        alt="The factor for ten degrees more against the activation energy from 0 to 160 kilojoules per mole. Three rising curves: from 0 to 10 "
            "degrees the steepest, it reaches 2 at 45; from 25 to 35 degrees at 53; from 200 to 210 degrees the flattest, at 132. A dashed line stands at 2.")
def curves(c):
    page(c, WIDE, H)
    f = frame(c, (0, 160), (1, 6), (0.9, 0.95, 8.6, 6.5))
    f.axes(r"E_\mathrm{a}", r"\mathrm{factor\ for\ ten\ degrees}", r"\mathrm{kJ/mol}", "", xticks=(0, 40, 80, 120, 160), yticks=(1, 2, 3, 4, 5, 6), over=0.25)
    c.path([f(0, 2), f(160, 2)], color=GREY, width=1.0, dash="dashed")
    text(c, *f(2, 2), "old rule", GREY, "above right", gap=2, size="footnotesize")
    for a, b, col in CASES:
        top = min(160, math.log(6) / math.log(2) * two(a, b))
        f.curve(lambda e, a=a, b=b: factor(e, a, b), 0, top, color=col, width=1.4)
        e = two(a, b)
        c.segment(f(e, 1), f(e, 2), color=col, width=0.6, dash="dashed")
        c.circle(f(e, 2), 0.09, n=30, color=col, fill="white", width=1.0)
    for e, y, w, col, pos in ((92, 5.2, r"0 to 10\,°C", COLD, "left"), (124, 5.2, r"25 to 35\,°C", READY, "right"), (124, 2.55, r"200 to 210\,°C", WARM, "right")):
        p = {92: (91, factor(91, 0, 10)), 124: (118, factor(118, 25, 35))}[e] if y > 3 else (138, factor(138, 200, 210))
        text(c, *f(*p), w, col, pos if y > 3 else "above left", gap=5, size="footnotesize")
    for e, w, col in ((45, "45", COLD), (53, "53", READY), (132, "132", WARM)):
        text(c, *(f(45, 2) if e == 45 else f(e, 1.13)), w, col, "above left" if e == 45 else "right", gap=4 if e == 45 else 2, size="footnotesize")
