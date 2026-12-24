"""O2, Chapter 5, fig:acy-ladder. The six steps of the ladder of acyl compounds, with the group that leaves."""

from _o2_05 import OUT, page, short, words

from chb.figlib import FULL, figure, tint

H = 3.5
STEPS = (("acid chloride", "acid chloride", r"$\mathrm{Cl^-}$"), ("anhydride", "anhydride", r"$\mathrm{RCOO^-}$"), ("thioester", "thioester", r"$\mathrm{RS^-}$"),
         ("ester", "ester, acid", r"$\mathrm{RO^-}$"), ("amide", "amide", r"$\mathrm{H_2N^-}$"), ("carboxylate", "carboxylate", "none"))


@figure("o2-05-ladder-of-acyl", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six steps go down from left to right. On each step stand a general formula with R and C=O, the name and the group that leaves. From the top: acid "
            "chloride, chloride ion; anhydride, RCOO minus; thioester, RS minus; ester and acid, RO minus; amide, H2N minus; carboxylate, no group. An arrow beside the "
            "stairs says: down goes without help.")
def ladder(c):
    page(c, FULL, H)
    w = 2.2
    for k, (kind, name, leaves) in enumerate(STEPS):
        x, y = 0.12 + w * k, 6.35 - 1.0 * k
        c.path([(x, y), (x + w, y), (x + w, y - (1.0 if k < 5 else 0.0))] if k < 5 else [(x, y), (x + w, y)], color="ink", width=1.4)
        c.polygon([(x, y), (x + w, y), (x + w, 0.1), (x, 0.1)], fill=tint("accent", 0.93 - 0.055 * k), color=None, layer=0)
        short(c, kind, x + 0.2, y + 0.95, OUT, bond=0.66)
        words(c, x + w / 2, y - 0.32, name)
        words(c, x + w / 2, y - 0.8, leaves, OUT)
    c.path([(8.3, 7.6), (12.9, 5.5)], color="accent", width=1.6, arrow="->")
    words(c, 9.4, 8.2, "down: without help", "accent", "right")
    words(c, 0.2, 1.0, "brown: what leaves", OUT, "right")
    words(c, 0.2, 0.5, "R: any chain", "ink", "right")
