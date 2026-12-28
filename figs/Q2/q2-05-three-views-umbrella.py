"""Q2, Chapter 5, fig:sad-three-views. Ammonia as a gas in a tube, as molecules that turn over, and as two valleys with a pass."""
from _q2_05 import BACK, FULL, HYBRID, PASS, STRUT, bead, figure, lines, np, page, tint, umbrella


@figure("q2-05-three-views-umbrella", size=(FULL, 2.9), kind="three-views",
        alt="Three pictures side by side. Left, a closed glass tube that looks empty. Middle, an ammonia molecule with its nitrogen atom above the three hydrogen atoms, below it the flat molecule, and below that the molecule with the nitrogen atom underneath. Right, a curve with two valleys and a hill between them, and a ball in the left valley.")
def views(c):
    page(c, FULL, 2.9)
    for x, words in ((2.15, "what you see"), (6.65, "what the atoms do"), (11.2, "what we draw")):
        c.text((x, 7.05), STRUT + words, color="muted")
    for x in (4.25, 9.05):
        c.segment((x, 0.3), (x, 7.2), color="light", width=0.6)
    # a closed tube of glass
    c.rounded_rect(1.55, 1.9, 2.75, 6.2, 0.55, color="#64748B", fill=tint("#38BDF8", 0.93), width=2.0, layer=BACK)
    c.segment((1.8, 2.7), (1.8, 5.4), color="white", width=2.6)
    lines(c, 2.15, 1.0, "A gas without colour.", "Nothing seems to happen.", color="muted")
    # three moments of one molecule
    for y, h in ((5.6, 38), (4.05, 0.01), (2.5, -38)):
        umbrella(c, (6.65, y), h=h, scale=0.0088, rn=0.28, rh=0.2, bond=101 if abs(h) > 1 else 99)
    for y in (4.85, 3.25):
        c.arrow((5.15, y - 0.38), (5.15, y + 0.38), color="ink", width=1.2)
        c.arrow((5.15, y + 0.38), (5.15, y - 0.38), color="ink", width=1.2)
    lines(c, 6.65, 1.0, "The nitrogen atom goes", "through the plane and back.", color="muted")
    # two valleys and a pass, a sketch: E = (q^2 - 1)^2
    q = np.linspace(-1.42, 1.42, 121)
    f = lambda v: np.array([11.4 + 1.1 * v, 2.3 + 2.7 * (v * v - 1) ** 2])
    c.path([f(v) for v in q], color=HYBRID, width=2.2)
    bead(c, f(-1.0) + (0, 0.23), 0.2)
    c.segment((9.35, 2.0), (13.2, 2.0), color="ink", width=0.8)
    c.arrow((9.35, 2.0), (9.35, 5.7), color="ink", width=0.8)
    c.text((9.2, 6.05), STRUT + "energy", pos="right", size="footnotesize", gap=0)
    c.text(f(0) + (0, 0.4), STRUT + "pass", color=PASS, gap=0)
    for v in (-1.0, 1.0):
        c.text((f(v)[0], 1.65), STRUT + "valley", size="footnotesize", gap=0)
    lines(c, 11.2, 1.0, "Two valleys and", "a pass, a sketch.", color="muted")
