"""I2, Chapter 3, fig:cis-hexol. The ion with four cobalt atoms, measured, and its mirror image."""

from _i2_03 import ELEMENT, LEFT, RIGHTHAND, ion, page, panel, space

from chb.figlib import FULL, figure

SIZE = {"Co": 0.33, "N": 0.2, "O": 0.2}


@figure("i2-03-hexol-and-mirror", size=(FULL, 2.95), aspect="auto", kind="molecule-3d",
        alt="Two drawings of an ion with one cobalt in the middle and three cobalt atoms around it. Two red oxygen atoms join each outer cobalt to the middle "
            "one, and each outer cobalt has four blue nitrogen atoms. The left drawing has the letter of its hand, and the right one is its mirror image.")
def hexol_and_mirror(c):
    page(c, FULL, 2.95)
    for k in range(2):
        x = 3.4 + 6.66 * k
        panel(c, x - 3.27, 0.1, x + 3.27, 7.4)
        atoms, sticks, turn = ion("1525674", mirror=bool(k))
        word, hue = ("Λ", LEFT) if turn > 0 else ("Δ", RIGHTHAND)
        letter = [e for e, _, _ in atoms]
        space(c, (x, 4.1), [(p, e if e == "Co" else "", ELEMENT[e], SIZE[e]) for e, _, p in atoms],
              [(i, j, "#94A3B8" if "N" in (letter[i], letter[j]) else hue) for i, j in sticks], 0, 0, 0.0058)
        c.text((x, 0.85), rf"\strut\textbf{{{word}}}", gap=0, color=hue)
        c.text((x, 0.4), r"\strut " + ("measured" if k == 0 else "the mirror image"), gap=0, color="mutedtext")
