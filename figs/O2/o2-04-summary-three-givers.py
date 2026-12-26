"""O2, Chapter 4, fig:gri-summary. Three givers and one C=O group."""

from _o2 import move, page
from _o2_04 import WATER, field, giver, go, new, plus, say, sk

from chb.figlib import FULL, figure

H = 2.9


@figure("o2-04-summary-three-givers", size=(FULL, H), kind="drawing",
        alt="Three rows, each with acetone in the middle. A reagent with a propyl group on magnesium gives 2-methylpentan-2-ol after move A and water. A hydride gives propan-2-ol after move A and water. "
            "An ylide with a CHCH3 group gives 2-methylbut-2-ene: the oxygen atom goes with phosphorus.")
def summary(c):
    page(c, FULL, H)
    for k, (y, name) in enumerate(((6.1, "a rich carbon atom"), (3.65, "a hydride"), (1.2, "an ylide"))):
        field(c, 0.05, y - 1.12, 13.4, y + 1.18)
        say(c, 0.25, y + 0.85, name, "mutedtext", "right")
        if k < 2:
            giver(c, ("propylmagnesium-bromide", "mild hydride")[k], 2.0, y - 0.15, 0.58)
        else:
            c.label((2.0, y - 0.15), r"\mathrm{CH_3CH{=}PPh_3}", pos="center")
        plus(c, 4.05, y - 0.15)
        sk(c, "acetone", 5.2, y - 0.15, 0.62)
        go(c, 6.5, y - 0.15, 2.1, "" if k == 2 else WATER)
        move(c, "A", 7.3 if k == 2 else 7.55, y + (0.55 if k == 2 else 0.72), 0.2)
        if k == 2:
            move(c, "L*", 7.82, y + 0.55, 0.2)
        d = sk(c, ("2-methylpentan-2-ol", "propan-2-ol", "2-methylbut-2-ene")[k], 10.6, y - 0.12, 0.62, h=(2,) if k == 1 else ())
        if k == 0:
            new(c, d, 3, 4)
        elif k == 1:
            new(c, d, 2, len(d.mol.atoms) + 1) if len(d.at) > len(d.mol.atoms) else None
        else:
            new(c, d, 2, 4)
