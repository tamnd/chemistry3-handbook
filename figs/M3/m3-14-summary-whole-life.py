"""M3, Chapter 14, fig:las-summary. Four stations of a part, each with its question and its equation."""

from _m3_14 import (
    FULL,
    METAL,
    PULL,
    RIGHT,
    SCRAP,
    WRONG,
    card,
    figure,
    page,
    says,
    tint,
    words,
)

BOXES = (("make", "how many kilograms?", r"$Q_\mathrm{make} = m\,H_\mathrm{m}$", METAL, 0.2, 4.9), ("use", "what does each step cost?", r"$N_\ast = \dfrac{Q_\mathrm{make,2} - Q_\mathrm{make,1}}{q_1 - q_2}$", PULL, 7.1, 4.9),
         ("repair", "for how many years?", r"$q_\mathrm{year} = \dfrac{Q_\mathrm{make}}{t} + q$", WRONG, 7.1, 1.0), ("back", "how much, and which guests?", r"$\bigl(c\,(1 - s)\bigr)^{k}$", SCRAP, 0.2, 1.0))


@figure("m3-14-summary-whole-life", size=(FULL, 3.4), kind="drawing",
        alt="Four boxes in a ring. Make: how many kilograms, mass times embodied energy. Use: what does each step cost, the crossing of two bills. Repair: for how many years, the making divided by the years plus the use. Back: how much and which guests, the share of one round to the power of the rounds.")
def life(c):
    page(c, FULL, 3.4)
    for head, ask, formula, ink, x, y in BOXES:
        card(c, x, y, x + 6.1, y + 3.0, color=ink, fill=tint(ink, 0.94))
        words(c, x + 3.05, y + 2.62, rf"\textbf{{{head}}}", colour=ink)
        c.text((x + 3.05, y + 1.5), formula)
        words(c, x + 3.05, y + 0.38, ask)
    for a, b in (((6.35, 6.4), (7.05, 6.4)), ((10.15, 4.85), (10.15, 4.05)), ((7.05, 2.5), (6.35, 2.5)), ((3.25, 4.05), (3.25, 4.85))):
        c.path([a, b], arrow="->", color=RIGHT, width=2.4)
    words(c, 6.7, 4.45, "the fifth line of the job", colour=RIGHT)
    says(c, 13.2, 0.4, "our words")
