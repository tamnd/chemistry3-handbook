"""O2, Chapter 14, fig:ser-check-fails. Penicillin and three changes."""

from _o2_14 import CENTRE, ENZYME, IN, NOTE, floor, general, mark, page, panel, penicillin, ring, serine, tag, words

from chb.figlib import FULL, figure

H = 3.3


@figure("o2-14-check-why-it-fails", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four fields. Field 0: penicillin with its ring of four, over the enzyme of the wall with its serine. Field 1: the same molecule with its ring of four opened, with an acid group "
            "and an N-H group. Field 2: the same molecule with its ring of four, and another group in the place of R. Field 3: penicillin over the enzyme of the wall, with a CH3 group where the "
            "OH group of the serine was.")
def changes(c):
    page(c, FULL, H)
    w, h, b = 6.6, 4.1, 0.6
    for k in range(4):
        x0, y0 = 0.08 + (w + 0.1) * (k % 2), 0.08 + (h + 0.05) * (1 - k // 2)
        panel(c, x0, y0, x0 + w, y0 + h, ENZYME if k == 0 else "muted", 0.97 if k == 0 else 0.985)
        if k:
            tag(c, x0 + 0.4, y0 + h - 0.4, str(k))
        else:
            words(c, x0 + w - 0.2, y0 + h - 0.35, "at the start", pos="left")
        if k in (0, 3):
            floor(c, x0 + 0.3, x0 + w - 0.3, y0 + 0.75, 0.55, name="enzyme of the wall")
            if k == 0:
                serine(c, x0 + 1.75, y0 + 1.3, b)
            else:
                _, at = general(c, "[CH3:7][CH3:6]", {6: (0, 0), 7: (-0.866, -0.5)}, x0 + 1.75, y0 + 1.3, names={7: ""}, colours={6: NOTE}, letters=(6,), h={6: "right"},
                                bond=b, anchor=6)
                c.path([at(7), at(7) + (0, -0.33)], color="ink", width=1.1)
                ring(c, at(6) + (0.13, 0), NOTE, r=0.42)
            _, at = penicillin(c, x0 + 2.75, y0 + 2.4, b, end="")
        elif k == 1:
            _, at = penicillin(c, x0 + 2.75, y0 + 1.8, b, end="", opened="water", colours={20: IN})
        else:
            _, at = penicillin(c, x0 + 2.75, y0 + 1.8, b, end="", names={17: "R'"}, colours={17: NOTE})
            ring(c, at(17), NOTE, r=0.36)
        mark(c, at(4), CENTRE, k=0.6, r=0.22)
