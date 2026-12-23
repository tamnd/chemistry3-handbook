"""O1, Chapter 14, fig:map-check-plan. Two plans for 2-methoxypropane."""

from _o1_14 import backward, mol, page, plus, words

from chb.figlib import FULL, figure

H = 2.0


@figure("o1-14-check-which-plan", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The target 2-methoxypropane with two open arrows. Plan A leads to a methoxide ion and 2-bromopropane. Plan B leads "
            "to the propan-2-olate ion and bromomethane.")
def which_plan(c):
    page(c, FULL, H)
    d = mol(c, "2-methoxypropane", 0.4, 2.5, 0.85)
    for k, (rich, poor) in enumerate((("methoxide", "2-bromopropane"), ("propan-2-olate", "bromomethane"))):
        y = 3.75 - 2.5 * k
        words(c, d.box[2] + 0.6, y, "AB"[k], "accent")
        x = d.box[2] + 1.1
        backward(c, (x, y), 1.4)
        a = mol(c, rich, x + 1.9, y, 0.85)
        plus(c, a.box[2] + 0.45, y)
        mol(c, poor, a.box[2] + 0.9, y, 0.85)
