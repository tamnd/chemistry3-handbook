"""P2, Chapter 4, fig:why-direction-table. Changes that run by themselves, with the heat of each one."""

from _p2_04 import DH_FUS, DH_PACK, DH_VAP, SURR, TABLE

from chb.figlib import FULL, figure, tint

FUS = DH_FUS / 1000
ROWS = [("hydrogen burns to water", TABLE["H2O(l)"]["dfH"]), ("water freezes at −10 °C", -FUS),
        ("a dye spreads in water", 0), ("a gas fills an empty flask", 0), ("ice melts at 25 °C", FUS),
        ("the salt of a cold pack dissolves", DH_PACK), ("water dries up in dry air", DH_VAP)]
S = 0.022


@figure("p2-04-direction-table", size=(FULL, 2.6), kind="graph", aspect="equal",
        alt="Seven changes that run by themselves, with bars for the energy of the system in kilojoules for each mole. "
            "Down: hydrogen burns, minus 286; water freezes at minus 10 degrees, minus 6. No change: a dye spreads, a gas "
            "fills an empty flask. Up: ice melts at 25 degrees, plus 6; the salt of a cold pack dissolves, plus 26; "
            "water dries up, plus 44.")
def direction_table(c):
    x0 = 12.6
    for k, (words, e) in enumerate(ROWS):
        y = -0.72 * k
        c.text((0, y), words, pos="right", gap=0)
        colour = SURR if e < 0 else "accent"
        if e:
            c.path([(x0, y - 0.21), (x0 + e * S, y - 0.21), (x0 + e * S, y + 0.21), (x0, y + 0.21)], closed=True,
                   color=colour, width=0.8, fill=tint(colour, 0.45))
        number = "0" if not e else f"{'+' if e > 0 else '−'}{abs(e):.0f}"
        c.text((x0 + max(e * S, 0) + 0.1, y), number, pos="right")
    c.segment((x0, 0.45), (x0, -0.72 * 6 - 0.45), width=0.7)
    c.text((x0 - 3.1, 0.85), "energy goes down", color=SURR)
    c.text((x0 + 1.45, 0.85), "goes up", color="accent")
