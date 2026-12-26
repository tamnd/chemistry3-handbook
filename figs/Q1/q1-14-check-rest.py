"""Q1, Chapter 14, fig:mis-check-rest. Five questions of a chemist; which of them can one determinant answer?"""

from _q1_14 import MOST, page, rows_of

from chb.figlib import figure

H = 1.95


@figure("q1-14-check-rest", size=(MOST, H), kind="drawing",
        alt="A table with five questions, a to e: the length of a bond in methane; the minus end of hydrogen chloride; which of two forms of ethane is lower; the strength of the bond of F2; whether two beryllium atoms hold together.")
def asks(c):
    page(c, MOST, H)
    rows_of(c, 0.3, 4.75, (0.9, 10.6), [
        ("a", r"How long is the bond $\mathrm{C{-}H}$ in methane?"),
        ("b", r"Which end of $\mathrm{HCl}$ is the negative one? Its dipole is 1.1 D."),
        ("c", "Which of two turned forms of ethane is lower?"),
        ("d", r"How much energy breaks the bond of $\mathrm{F_2}$?"),
        ("e", "Do two beryllium atoms hold together?")], head=("", "The question"))
