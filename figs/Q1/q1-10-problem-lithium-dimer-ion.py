"""Q1, Chapter 10, fig:ion-problem-lithium. The lowest places of four curves: length and depth. Values: linstrom2026, dunning2024."""

from _q1_10 import GREY, INK, MINUS, NARROW, PLUS, figure, frame, page, text

H = 3.0
POINTS = ((r"\mathrm{H_2}", 74.1, 4.75, PLUS, "right"), (r"\mathrm{H_2^+}", 105.7, 2.79, PLUS, "below left"),
          (r"\mathrm{Li_2}", 267.3, 1.056, MINUS, "above"), (r"\mathrm{Li_2^+}", 311, 1.297, MINUS, "below"))


@figure("q1-10-problem-lithium-dimer-ion", size=(NARROW, H), kind="graph",
        alt="Four points in a graph of energy against bond length, all below a dashed line at zero. The hydrogen molecule at 74 picometres and minus 4.75 electronvolts, its ion at 106 and minus 2.79, the lithium molecule at 267 and minus 1.06, its ion at 311 and minus 1.30.")
def lowest(c):
    page(c, NARROW, H)
    f = frame(c, (0, 350), (-5.5, 0.4), (1.3, 1.0, 12.1, 6.7))
    c.path([f(0, -5.5), f(0, 0.4)], color=INK, width=0.6, arrow="->")
    c.path([f(0, -5.5), f(350, -5.5)], color=INK, width=0.6, arrow="->")
    for e in range(-5, 1):
        c.path([f(0, e), f(350, e)], color="light" if e else GREY, width=0.4 if e else 1.0, dash="solid" if e else "dashed", layer=0)
        c.label(f(0, e), f"{e}", pos="left", gap=3, size="footnotesize", tick=True)
    for r in range(25, 350, 25):
        c.path([f(r, -5.5), f(r, 0)], color="light", width=0.4, layer=0)
        if r % 50 == 0:
            c.label(f(r, -5.5), f"{r}", pos="below", gap=3, size="footnotesize", tick=True)
    text(c, *f(4, 0.4), "energy (eV)", pos="right", gap=2)
    text(c, 12.2, 0.35, "distance (pm)", pos="left", gap=0)
    text(c, *f(345, 0), "separate parts", GREY, "above left", gap=3)
    for name, r, d, col, pos in POINTS:
        c.point(f(r, -d), color=col, r=3.4)
        c.label(f(r, -d), name, pos=pos, gap=6, color=col)
