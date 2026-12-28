"""Q2, Chapter 2, fig:lev-safe. Four molecules for the check question. The places are those of the records, the ethene is turned here."""
from _q2_02 import FULL, INK, STRUT, card, figure, lines, molecule, np, page, structure

from chb.figlib import elements, models


@figure("q2-02-check-which-is-safe", size=(FULL * 0.95, 2.35), kind="molecule-3d",
        alt="Four panels with ball and stick models. A: ethanol in its own shape. B: water in its own shape. C: two hydrogen atoms at a distance of 300 pm, joined by a dashed line. "
            "D: ethene, with one half turned by a right angle against the other.")
def four(c):
    page(c, FULL * 0.95, 2.35)
    says = (("ethanol,", "its own shape"), ("water,", "its own shape"), ("hydrogen,", "nuclei 300 pm apart"), ("ethene, one half", "turned by 90°"))
    for i, words in enumerate(says):
        x = 0.1 + 3.17 * i
        card(c, x, 0.1, x + 3.05, 5.85, color="muted")
        c.text((x + 0.3, 5.45), STRUT + "ABCD"[i], color=INK)
        lines(c, x + 1.52, 1.0, *words, size="small")
    molecule(c, structure("structures/ethanol.yaml"), turn=20, tilt=15, scale=0.56, at=(1.66, 3.3))
    molecule(c, structure("structures/water.yaml"), turn=0, tilt=0, scale=0.75, at=(4.79, 3.3))
    s = 0.62
    a, b = (7.96 - 1.5 * s, 3.3), (7.96 + 1.5 * s, 3.3)
    c.segment(a, b, color="muted", width=0.9, dash="dashed")
    for p in (a, b):
        elements.atom(c, p, "H", s * models.radius("H"), "none")
    cc, ch, angle = 1.33, 1.09, np.radians(121)
    atoms = [("C", (-cc / 2, 0, 0)), ("C", (cc / 2, 0, 0))]
    for z in (1, -1):
        atoms.append(("H", (-cc / 2 + ch * np.cos(angle), z * ch * np.sin(angle), 0)))
        atoms.append(("H", (cc / 2 - ch * np.cos(angle), 0, z * ch * np.sin(angle))))
    spot = [models.view(np.array(p, float), 28, 24) for _, p in atoms]
    at = np.array((11.13, 3.3))
    parts = [(min(spot[i][2], spot[j][2]), "stick", i, j) for i, j in ((0, 1), (0, 2), (0, 4), (1, 3), (1, 5))] + [(q[2], "ball", i, i) for i, q in enumerate(spot)]
    for _, what, i, j in sorted(parts):
        if what == "stick":
            c.segment(at + s * spot[i][:2], at + s * spot[j][:2], color=INK, width=1.3)
        else:
            elements.atom(c, at + s * spot[i][:2], atoms[i][0], s * models.radius(atoms[i][0]), "none")
