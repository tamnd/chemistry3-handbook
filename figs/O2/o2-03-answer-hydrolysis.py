"""O2, Chapter 3, fig:imi-answer-back. The way back from the imine of benzaldehyde to the aldehyde, in order, with the letters."""

from _o2_03 import FULL, card, corner, figure, frame, move, page, sign, step, tag

way = step("water-and-the-imine-of-benzaldehyde")
H = 3.2
ORDER = "DBEAC"


@figure("o2-03-answer-hydrolysis", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Six frames in order: D, the imine takes a proton. B with the letter A of the move: water attacks. E: a water molecule carries a proton from "
            "oxygen to nitrogen. A with the letter L of the move: the amine leaves. C: the amine takes the last proton. The last frame has "
            "benzaldehyde and the ion of the amine.")
def answer(c):
    page(c, FULL, H)
    for k in range(6):
        row, col = divmod(k, 3)
        x, y = 0.05 + 4.55 * col, 4.1 if row == 0 else 0.1
        card(c, x, y, x + 4.05, y + 3.85, dash="solid" if k < 5 else "dashed")
        if k < 5:
            tag(c, x + 0.38, y + 3.47, ORDER[k])
        if k in (1, 3):
            move(c, "A" if k == 1 else "L", x + 0.95, y + 3.47)
        frame(c, way, k + 1, x + 2.05, y + 1.75, bond=0.64, middle=True, traffic=k in (0, 2, 4))
        if col < 2:
            sign(c, x + 4.3, y + 1.9, "<=>", 0.4)
    corner(c, 13.05, 7.8, "acid")
