"""E2, Chapter 6: four swings, and which of them moves the middle of the plus away from the middle of the minus."""

from _e2_06 import FINE, FULL, GREY, HEAT, card, ch, figure, heat, page, words

H = 3.05
def swing(c, x, y, atoms, dipole):
    """Atoms as (symbol, dx, dy) round (x, y), and the arrow of the dipole moment, from the minus to the plus end."""
    for s, a, b in sorted(atoms, key=lambda t: t[0] == "C"):
        ch.atom(c, (x + a, y + b), s, r=0.3, show="symbol")
    if dipole != (0, 0):
        c.arrow((x + dipole[2], y + dipole[3]), (x + dipole[2] + dipole[0], y + dipole[3] + dipole[1]), color="#1D4ED8", width=2.0)


D = 0.5                                   # the drawn distance of C and O at rest
COLUMNS = (
    (1.7, "N₂, longer and shorter", ([("N", -0.36, 0), ("N", 0.36, 0)], (0, 0)), ([("N", -0.21, 0), ("N", 0.21, 0)], (0, 0)), False),
    (5.05, "CO₂, both out, both in", ([("O", -D - 0.17, 0), ("C", 0, 0), ("O", D + 0.17, 0)], (0, 0)), ([("O", -D + 0.12, 0), ("C", 0, 0), ("O", D - 0.12, 0)], (0, 0)), False),
    (8.4, "CO₂, bends", ([("O", -0.47, -0.12), ("C", 0, 0.17), ("O", 0.47, -0.12)], (0, 0.75, 1.15, -0.35)), ([("O", -0.47, 0.12), ("C", 0, -0.17), ("O", 0.47, 0.12)], (0, -0.75, 1.15, 0.35)), True),
    (11.75, "CO₂, one out, one in", ([("O", -D - 0.14, 0), ("C", 0.08, 0), ("O", D - 0.02, 0)], (0.8, 0, -0.4, 0.55)), ([("O", -D + 0.02, 0), ("C", -0.08, 0), ("O", D + 0.14, 0)], (-0.8, 0, 0.4, 0.55)), True),
)


@figure("e2-06-n2-stays-dark", size=(FULL, H), kind="molecule-3d",
        alt="Four columns, each with the two ends of a swing drawn one over the other. Nitrogen gets longer and shorter, no arrow. Carbon dioxide with both oxygen atoms going out and in, no arrow. Carbon dioxide that bends up and down, with an arrow of the dipole moment that points up and then down. Carbon dioxide with one oxygen atom going out while the other comes in, with an arrow that points right and then left. The first two let infrared light pass, the last two take it.")
def draw(c):
    page(c, FULL, H)
    for x, name, first, second, takes in COLUMNS:
        color = HEAT if takes else GREY
        card(c, x - 1.6, 0.85, x + 1.6, 7.0, color=color, fill="white")
        words(c, x, 7.35, name, size=FINE)
        for y, (atoms, dipole) in ((5.85, first), (3.35, second)):
            swing(c, x, y, atoms, dipole)
        c.arrow((x, 5.1), (x, 4.2), color="muted", both=True, width=0.8)
        words(c, x, 2.1, "the charge moves" if takes else "plus and minus stay")
        words(c, x, 1.65, "to and fro" if takes else "in the middle")
        if takes:
            heat(c, (x - 1.3, 1.17), (x + 1.3, 1.17), width=1.3, tip=False)
            words(c, x, 0.45, "takes infrared light", HEAT)
        else:
            words(c, x, 1.17, "no arrow", GREY, size=FINE)
            words(c, x, 0.45, "lets it pass", GREY)
