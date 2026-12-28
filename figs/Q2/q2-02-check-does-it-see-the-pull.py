"""Q2, Chapter 2, fig:lev-pull. Four curves for a pair of argon atoms, drawn for the check question and not computed."""
from _q2_02 import FORCE, FULL, HYBRID, INK, SLOPE, STRUT, figure, frame, np, page


@figure("q2-02-check-does-it-see-the-pull", size=(FULL * 0.95, 2.75), aspect="auto", kind="graph",
        alt="Four curves of the energy against the distance of two argon atoms. All rise steeply at short distances. A and C go under zero and have a valley near 400 pm. B and D stay above zero and fall evenly to it.")
def four(c):
    page(c, FULL * 0.95, 2.75)
    f = frame(c, (300, 700), (-1.6, 2.2), (1.3, 1.1, 12.0, 6.3))
    f.axes("", "", grid=False, xticks=[300, 400, 500, 600, 700], yticks=[0], yticklabels=["0"])
    c.text((0.1, 6.65), STRUT + "energy", pos="right", gap=0)
    c.text((6.65, 0.28), STRUT + "distance of the two nuclei, pm")
    c.segment(f(300, 0), f(700, 0), color="muted", width=0.8, dash="dashed")
    r = np.linspace(300, 695, 500)

    def valley(depth, r0):
        return depth * ((r0 / r) ** 12 - 2 * (r0 / r) ** 6)

    curves = ((valley(1.25, 380), INK, "solid"), (valley(0.65, 405), HYBRID, "dashed"), (2.1 * np.exp(-(r - 345) / 33), SLOPE, "solid"), (2.1 * np.exp(-(r - 392) / 42), FORCE, "dashed"))
    for y, colour, dash in curves:
        c.curve([f(a, b) for a, b in zip(r, y, strict=True) if b < 2.1], color=colour, width=1.6, dash=dash)
    for name, x, h, colour in (("A", 385, -1.47, INK), ("C", 425, -0.33, HYBRID), ("B", 368, 1.55, SLOPE), ("D", 411, 1.75, FORCE)):
        c.text(f(x, h), STRUT + name, color=colour)
