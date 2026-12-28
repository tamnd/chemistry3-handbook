"""Q2, Chapter 8, fig:sur-opening. One reaction in the gas and in water: the same three pictures, and two hills."""
from _q2_08 import BAD, FULL, HYBRID, INK, SEA, exchange, figure, frame, lines, np, page, sea, water


def hill(top, x):
    return top * np.exp(-(x / 0.42) ** 2)


@figure("q2-08-opening-one-reaction-two-speeds", size=(FULL, 3.4), kind="energy-profile",
        alt="Two rows with the same three pictures: a chloride ion beside a molecule of chloromethane, the pass with carbon between two chlorine atoms, and the end with the other chlorine atom free. Upper row, an empty box, with a low hill marked 12. Lower row, the same on a blue ground with water molecules around, with a high hill marked 111 kJ/mol.")
def chart(c):
    page(c, FULL, 3.4)
    sea(c, 0.05, 0.1, 9.0, 4.15, k=0.85)
    for y, name in ((6.35, "gas"), (2.15, "water")):
        for x, w in ((1.78, "start"), (4.48, "pass"), (7.14, "end")):
            exchange(c, (x, y), 0.39, w)
        lines(c, 0.25, y + 1.65, name, pos="right", color=HYBRID if name == "water" else "ink")
    for p, a in (((0.65, 1.15), 95), ((0.6, 3.05), -80), ((2.1, 0.55), 60), ((3.2, 3.55), 200), ((3.5, 1.05), 90), ((4.75, 0.5), 20), ((5.9, 0.85), 150), ((6.0, 3.45), 230), ((4.65, 3.6), 280), ((7.5, 0.55), 130), ((7.0, 3.6), 250), ((8.45, 1.05), 105), ((8.4, 3.2), 262)):
        water(c, p, a, 0.6)
    for y0, top, col in ((4.75, 12, INK), (0.55, 111, BAD)):
        f = frame(c, (-1, 1), (0, 120), (9.6, y0, 13.2, y0 + 3.2))
        c.segment(f(-1, 0), f(1, 0), color="muted", width=0.8)
        xs = np.linspace(-1, 1, 121)
        c.path(f.pts(xs, hill(top, xs)), color=col, width=2.0)
        c.text(f(0, top), rf"\strut {top} kJ/mol", pos="above", gap=3, color=col)
    lines(c, 11.4, 0.25, "way of the reaction", size="footnotesize", color="muted")
