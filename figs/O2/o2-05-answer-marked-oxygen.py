"""O2, Chapter 5, fig:acy-answer-mark. Where the heavy oxygen of methyl benzoate can go: the way through the two middles."""

from _o2_05 import CROSS, IN, OUT, PLACES, TRAFFIC, general, heavy, page, panel, words

from chb.figlib import FULL, figure, molecules

H = 3.3
NAMES = {1: "Ar"}


@figure("o2-05-answer-marked-oxygen", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Upper row: the marked ester and hydroxide, a middle with the mark at the oxygen atom with the minus sign, and a second middle in which the proton sits at the marked "
            "oxygen atom. Lower row: from the first middle the OCH3 group leaves, and a benzoate ion with the mark is left. From the second middle the marked OH leaves, and "
            "an ester without the mark is left, with a marked hydroxide ion.")
def answer(c):
    page(c, FULL, H)
    y = 6.5
    _, at = general(c, "[CH3:1][C:2](=[O:3])[CH3:4]", PLACES, 0.2, y, NAMES | {4: "OMe"}, {4: OUT}, bond=0.74)
    heavy(c, at(3))
    words(c, 1.4, 5.35, r"and $\mathrm{HO^{-}}$", IN)
    for x, minus, name in ((4.55, 3, "first middle"), (9.95, 6, "second middle")):
        o = "[O-:3]" if minus == 3 else "[OH:3]"
        p = "[OH:6]" if minus == 3 else "[O-:6]"
        _, at = general(c, f"[CH3:1][C:2]({o})({p})[CH3:4]", CROSS, x, y - 0.1, NAMES | {4: "OMe"}, {4: OUT, 6: IN}, bond=0.78, h={3: "right", 6: "right"})
        heavy(c, at(3), (-0.28, 0.08))
        words(c, x + 1.2, 8.1, name, "muted")
    for x, t, ink in ((3.15, "in", IN), (8.1, r"$\mathrm{H^+}$ moves", TRAFFIC)):
        molecules.reaction_arrow(c, (x, y - 0.1), "<=>", 0.85)
        words(c, x + 0.42, y + 0.4, t, ink)
    panel(c, 2.6, 0.3, 7.5, 3.7, "muted", 0.96)
    _, at = general(c, "[CH3:1][C:2](=[O:3])[O-:4]", PLACES, 3.2, 2.35, NAMES, {4: IN}, bond=0.74)
    heavy(c, at(3))
    words(c, 5.0, 2.2, "+", pos="right")
    words(c, 5.5, 2.2, r"$\mathrm{MeOH}$", OUT, "right")
    words(c, 5.05, 0.75, "formed: benzoate with the mark")
    c.path([(5.35, 5.1), (5.35, 3.85)], width=1.2, arrow="->")
    words(c, 5.5, 4.5, "OMe out", OUT, "right")
    panel(c, 7.8, 0.3, 13.36, 3.7, "muted", 0.96)
    _, at = general(c, "[CH3:1][C:2](=[O:3])[CH3:4]", PLACES, 8.4, 2.35, NAMES | {4: "OMe"}, {4: OUT, 3: IN}, bond=0.74)
    words(c, 10.75, 2.2, "+", pos="right")
    words(c, 11.45, 2.2, r"$\mathrm{HO^{-}}$", pos="right")
    heavy(c, (11.65, 2.2), (0.12, 0.3))
    words(c, 10.58, 0.75, "left over: ester without the mark")
    c.path([(10.75, 3.85), (10.75, 5.1)], width=1.2, arrow="<->")
    words(c, 10.9, 4.5, "marked OH out", pos="right")
    words(c, 0.1, 2.6, "Ar: benzene ring", "muted", "right")
    words(c, 0.1, 2.1, r"Me: $\mathrm{CH_3}$", "muted", "right")
    heavy(c, (0.2, 1.6), (0, 0))
    words(c, 0.45, 1.6, "heavy oxygen", "muted", "right")
