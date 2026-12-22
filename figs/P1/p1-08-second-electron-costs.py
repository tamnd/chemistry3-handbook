"""P1, Chapter 8, fig:pul-second-electron-costs. The energy of an oxygen atom that takes one electron and then another."""

from _p1_08 import LEFT, PUSH

from chb.figlib import WIDE, figure, tint

ONE, TWO = -141.0, (744.0 - 141.0, 844.0 - 142.0)      # kJ/mol: the first from the WebBook; the second from two tables
assert TWO == (603.0, 702.0)


@figure("p1-08-second-electron-costs", size=(WIDE, 2.9), kind="energy-profile",
        alt="Three levels of energy. An oxygen atom with two free electrons is at zero. The ion with one negative charge and "
            "one free electron is 141 kilojoules per mole lower. The ion with two negative charges lies far above both, "
            "somewhere between 600 and 700, and it is drawn as a band because two tables differ.")
def second(c):
    k = 0.0052
    c.path([(-0.4, 0), (9.2, 0)], color="muted", width=0.6, dash="dotted")
    c.segment((0, 0), (2.2, 0), width=1.6)
    c.segment((3.5, k * ONE), (5.7, k * ONE), width=1.6, color=LEFT)
    c.polygon([(7.0, k * TWO[0]), (9.2, k * TWO[0]), (9.2, k * TWO[1]), (7.0, k * TWO[1])], fill=tint(PUSH, 0.45), color=PUSH, width=0.8)
    c.arrow((2.85, 0), (2.85, k * ONE), color=LEFT, width=1.4)
    c.arrow((6.35, k * ONE), (6.35, k * sum(TWO) / 2), color=PUSH, width=1.4)
    c.label((2.75, k * ONE - 0.05), r"-141", pos="below", color=LEFT)
    c.label((6.2, 1.5), r"\approx +800", pos="left", color=PUSH)
    c.label((1.1, 0), r"\mathrm{O} + 2\,\mathrm{e}^{-}", pos="above", gap=5)
    c.label((4.6, k * ONE), r"\mathrm{O}^{-} + \mathrm{e}^{-}", pos="below", gap=5)
    c.label((8.1, k * TWO[1]), r"\mathrm{O}^{2-}", pos="above", gap=5)
    c.text((0.0, 3.6), "energy in kJ/mol", pos="right", color="muted")
