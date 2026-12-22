"""F1, Chapter 8, fig:vec-same-arrow. One molecule at two places: the places change, and the arrow of a bond does not."""

from _f1_08 import FIRST, H1, H2, HEAVY, OH1, SECOND, O, nucleus

from chb.figlib import FULL, figure

K = 2.6
MOVE = (1.0, 0.5)                                          # angstrom, the shift of the text


@figure("f1-08-same-arrow", size=(FULL, 2.2), kind="drawing",
        alt="A molecule of water twice. The second one is shifted one angstrom to the right and half an angstrom up. Its oxygen is at "
            "1.00 and 0.62 instead of 0 and 0.12. In both, the arrow from O to the first H is minus 0.757 and minus 0.587.")
def same_arrow(c):
    c.fixed = 1.0
    for (dx, dy), side in (((-1.1, 0), -1), ((-1.1 + 2.7, 0.5), 1)):
        o, h1, h2 = ((K * (p[0] + dx), K * (p[1] + dy)) for p in (O, H1, H2))
        c.segment(o, h2, width=2.4, color="muted")
        for p, symbol in ((o, "O"), (h1, "H"), (h2, "H")):
            nucleus(c, p, symbol)
        c.arrow(o, h1, color=FIRST, width=HEAVY)
        c.label((h2[0] + 0.35, h2[1]), r"\mathrm{H}", pos="right", gap=0)
        mine = (0.0, 0.0) if side < 0 else MOVE
        c.text((o[0], o[1] + 0.35), f"O at ({O[0] + mine[0]:.2f}, {O[1] + mine[1]:.2f})", pos="above", gap=0)
        c.text((h1[0] + 0.05, h1[1] - 0.3), f"H at ({H1[0] + mine[0]:.2f}, {H1[1] + mine[1]:.2f})".replace("-", "−"), pos="below", gap=0)
        c.text(((o[0] + h1[0]) / 2 - 0.15, (o[1] + h1[1]) / 2 + 0.25), "(−0.757, −0.587)", pos="left", gap=0, color=FIRST)
    assert [round(float(v), 3) for v in OH1[:2]] == [-0.757, -0.587] or round(float(OH1[1]), 4) == -0.5865
    c.arrow((-1.35, 0.55), (0.55, 1.5), color=SECOND, width=1.0, dash="dashed")
    c.text((-0.6, 1.3), "move", pos="above", gap=0, color=SECOND)
