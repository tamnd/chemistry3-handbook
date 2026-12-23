"""Q1, Chapter 7, fig:gue-opening. Five curves for a flat box, and the energy of each in units of the lowest level."""

from _q1_07 import FULL, INK, PLUS, SQUARE, TOTAL, W, WALL, area, bar, energy, feet, fin, frame, np, page, parabola, pieces, table, tent, text, walls

from chb.figlib import figure

H = 3.0
HANDS = ((tent, "a tent"), (table(3 / 8), "a table"), (fin, "a fin"), (feet, "flat feet"), (parabola, "a parabola"))
E = [energy(g) for g, _ in HANDS]
assert [round(e, 2) for e in E] == [1.22, 1.08, 1.42, 1.33, 1.01] and min(E) > 1 and round(100 * (max(E) - 1)) == 42


@figure("q1-07-opening-five-hands", size=(FULL, H), kind="graph",
        alt="Five boxes with five curves: a tent, a table with ramps, a fin that leans to the right, a hill with flat feet and a parabola. Below each stands a bar for its energy: 1.22, 1.08, 1.42, 1.33 and 1.01. "
            "All bars reach over a dashed line at 1, the lowest level.")
def hands(c):
    page(c, FULL, H)
    w, y0, y1 = 1.7, 5.0, 6.9
    f = frame(c, (0, 1), (0, 1.6), (0, 0.75, 1, 4.0))
    line = f(0, 1)[1]
    c.segment((1.55, line), (W - 0.15, line), color=TOTAL, width=1.0, dash="dashed")
    c.segment((1.55, f(0, 0)[1]), (W - 0.15, f(0, 0)[1]), color=WALL, width=0.6)
    text(c, 1.4, line, "1", INK, "left", gap=1)
    text(c, 1.4, f(0, 0)[1], "0", INK, "left", gap=1)
    text(c, 0.15, 4.35, "$E/E_1$", INK, "right", gap=0)
    for i, ((g, name), e) in enumerate(zip(HANDS, E)):
        x = 2.0 + i * 2.3
        b = frame(c, (0, 1), (0, 1.0), (x, y0, x + w, y1))
        xs = np.linspace(0, 1, 161)
        area(c, b, [(0, 0), *[(u, g(u)) for u in xs], (1, 0)], PLUS, 0.88)
        c.path([b(u, g(u)) for u in xs], color=PLUS, width=1.7)
        walls(c, x, x + w, y0, y1 + 0.2)
        bar(c, x + w / 2, f(0, 0)[1], f(0, e)[1], 0.8, SQUARE)
        text(c, x + w / 2, f(0, e)[1], f"{e:.2f}", INK, "above", gap=2)
        text(c, x + w / 2, 0.38, name, INK)
