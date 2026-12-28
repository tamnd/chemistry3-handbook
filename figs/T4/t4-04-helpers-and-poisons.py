"""T4, Chapter 4, Section 4. What the helpers do and what the poisons do. Drawn as an idea."""

from _t4_04 import FULL, IRON, KALI, RIGHT, STONE, WRONG, figure, iron, page, pt, rect, says, tint, words

H = 3.4


def row(c, y, name, does, ink):
    words(c, 5.2, y, name, pos="right", colour=ink)
    words(c, 7.8, y, does, pos="right")


@figure("t4-04-helpers-and-poisons", size=(FULL, H), kind="drawing",
        alt="A table with four rows and small pictures. Helpers: alumina stands between grains of iron, so that they do not grow together. Potassium lies on the iron, so that nitrogen comes apart more easily and ammonia leaves sooner. Poisons: sulfur sits on the iron and stays. Oxygen from water or carbon monoxide sits there and leaves again when the gas is clean.")
def way(c):
    page(c, FULL, H)
    words(c, 0.2, 8.2, "helpers", pos="right", colour=RIGHT)
    words(c, 0.2, 4.0, "poisons", pos="right", colour=WRONG)
    c.segment((0.2, 4.35), (13.3, 4.35), width=0.8, color="light")
    for x, y, r in ((1.0, 7.2, 0.5), (2.35, 7.35, 0.55), (3.7, 7.1, 0.5)):
        c.circle((x, y), r, color=IRON, width=1.0, fill=tint(IRON, 0.5))
    for x in (1.66, 3.05):
        rect(c, x - 0.1, 6.75, x + 0.1, 7.7, colour=STONE, fill=tint(STONE, 0.5))
    row(c, 7.2, "alumina", ["stands between the grains, so that", "they do not grow together"], RIGHT)
    sit = iron(c, 0.6, 5.0, 9)
    for x in (1.0, 2.9):
        c.circle((x, sit + 0.02), 0.2, color=KALI, width=1.0, fill=tint(KALI, 0.5))
    pt.molecule(c, (1.95, sit + 0.4), "N2", r=0.22, turn=0)
    row(c, 5.3, "potassium", ["nitrogen comes apart more easily,", "and ammonia leaves sooner"], RIGHT)
    sit = iron(c, 0.6, 2.85, 9)
    for x in (0.8, 1.6, 2.4, 3.2):
        pt.molecule(c, (x, sit), "S", r=0.24)
    row(c, 3.05, "sulfur", ["sits on the iron and stays"], WRONG)
    sit = iron(c, 0.6, 1.05, 9)
    for x in (0.8, 2.4):
        pt.molecule(c, (x, sit), "O", r=0.24)
    pt.molecule(c, (3.3, sit + 0.5), "H2O", r=0.2, turn=20)
    row(c, 1.25, "oxygen", ["from water or carbon monoxide:", "leaves again when the gas is clean"], WRONG)
    says(c, 13.3, 0.25, "drawn as an idea")
