"""P3, Chapter 11, fig:osm-lab-paper. Paper for the five freezing points."""

from _p3_11 import BRINE, curve, draw, freezes, lowering, page, physics, top, words

from chb.figlib import WIDE, figure


@figure("p3-11-lab-freezing-graph", size=(WIDE, 3.4), aspect="auto", kind="graph",
        alt="Squared paper. To the right the moles of salt in a kilogram of water from 0 to 2, downward the temperature from 0 to minus 8 degrees. A full line falls from 0 to minus 6.9 degrees at 2. A dashed line, for ions that count fully, falls to minus 7.4. Small marks at the top show the five cups.")
def paper(c):
    page(c, WIDE, 3.4)
    f = physics.Frame(c, (0, 2), (-8, 0), box=(1.2, 1.2, 10.4, 7.4))
    for k in range(41):
        c.segment(tuple(f(0.05 * k, -8)), tuple(f(0.05 * k, 0)), color="#D1D5DB" if k % 5 else "#9CA3AF", width=0.35 if k % 5 else 0.7)
    for k in range(33):
        c.segment(tuple(f(0, -0.25 * k)), tuple(f(2, -0.25 * k)), color="#D1D5DB" if k % 4 else "#9CA3AF", width=0.35 if k % 4 else 0.7)
    f.axes("", "", "", "", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=list(range(-8, 1)), over=0.15)
    seen = [round(-lowering("NaCl", b), 1) if b else 0.0 for b in (0, 0.342, 0.684, 1.027, 1.711)]
    assert seen == [0.0, -1.2, -2.3, -3.5, -5.9], (seen, freezes(10))
    draw(c, f, curve(lambda b: -lowering("NaCl", b) if b > 0 else 0.0, 0, 2), BRINE, 2.0)
    draw(c, f, [(0, 0), (2, -4 * 1.86)], "ink", 1.2, "dashed")
    for b, name in ((0, "0"), (0.342, "2"), (0.684, "4"), (1.027, "6"), (1.711, "10")):
        q = f(b, 0)
        c.segment((q[0], q[1]), (q[0], q[1] + 0.18), color=BRINE, width=1.2)
        words(c, q[0], q[1] + 0.4, name, BRINE, size="footnotesize")
    words(c, 10.6, 8.2, "grams of salt in 100 g of water", BRINE, pos="left", size="footnotesize")
    top(c, 7.8, "°C", 0.35)
    for x0, x1, y, t, col, pos in ((1.22, 1.55, -2.5, "foreseen", BRINE, "right"), (0.14, 0.72, -5.5, "ions count fully", "ink", "right")):
        a, b = f(x0, y - 0.33), f(x1, y + 0.33)
        c.path([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], closed=True, fill="white", color=None)
        words(c, a[0] + 0.1, (a[1] + b[1]) / 2, t, col, pos=pos)
    c.segment(tuple(f(1.4, -2.9)), tuple(f(1.3, -lowering("NaCl", 1.3) + 0.12)), color="muted", width=0.8)
    c.segment(tuple(f(0.72, -5.45)), tuple(f(1.42, -4 * 1.33 - 0.05)), color="muted", width=0.8)
    words(c, 5.8, 0.3, "moles of salt in 1 kg of water", "mutedtext")
