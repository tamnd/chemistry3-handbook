"""Q2, Chapter 11, fig:chg-trust. What can be measured and how well our runs get it."""

from _q2_11 import FIELD, FULL, GREY, HF, MU, PRICE, dipole, grid_table, levels, page

from chb.figlib import figure


@figure("q2-11-how-far-to-trust", size=(FULL, 2.5), kind="drawing",
        alt="A table with three columns. The dipole moment and the price of the first electron from the highest level of two methods have a mean miss against a measurement. "
            "Charges, orbital pictures and colours of a wall have the words no measured value in the last column.")
def fig(c):
    page(c, FULL, 2.5)
    six = ("water", "methanol", "formaldehyde", "ammonia", "dimethyl-ether", "acetone")
    mu = sum(abs(dipole(s) - MU[s]) for s in six) / 6
    miss = {m: sum(abs(-levels(s, m)[0] - v) for s, v in PRICE.items()) / len(PRICE) for m in ("HF", "B3LYP")}
    r = [["dipole moment, B3LYP", "gas in a field", f"{mu:.2f} D, 6 molecules"],
         ["highest level, Hartree-Fock", "light takes an electron", f"{miss['HF']:.1f} eV, 10 molecules"],
         ["highest level, B3LYP", "the same", f"{miss['B3LYP']:.1f} eV, 10 molecules"],
         ["charge of an atom", "nothing", "name the rule"],
         ["picture of one orbital", "nothing", "name the turn"],
         ["colour on a wall", "the potential, not the wall", "name wall and scale"]]
    t = grid_table(c, r, ["result of a run", "what can test it", "mean miss of our runs"], [4.75, 4.2, 4.4], (0.05, 6.15), height=0.86, color=GREY)
    t.tint(row=(3, 5), color=FIELD, k=0.93)
    c.segment((0.05, t.top - 3 * 0.86), (13.4, t.top - 3 * 0.86), color=GREY, width=0.9)
