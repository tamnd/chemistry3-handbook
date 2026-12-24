"""O2, Chapter 4, fig:gri-cannot-meet. Groups that give a proton, groups with C=O, and groups that a rich carbon atom leaves in peace."""

from _o2 import RIGHT, page, tint
from _o2_04 import field, say

from chb.figlib import FULL, figure

H = 2.35
PROTON, PAIR = "#BE123C", "#B45309"


@figure("o2-04-groups-it-cannot-meet", size=(FULL, H), kind="drawing",
        alt="Three fields. Upper left, groups that give a proton: ROH, R2NH and RCOOH. Lower left, groups that take the pair: aldehyde, ketone and ester. On the right, groups that it leaves in peace: "
            "an ether, C=C, and an acetal.")
def groups(c):
    page(c, FULL, H)
    for y, colour, words, end, items in (
            (3.05, PROTON, "give it a proton", "it becomes R-H", ((r"\mathrm{R{-}OH}", "alcohol"), (r"\mathrm{R_2N{-}H}", "amine"), (r"\mathrm{RCOO{-}H}", "acid"))),
            (0.05, PAIR, "take its pair", "it becomes part of them", ((r"\mathrm{RCH{=}O}", "aldehyde"), (r"\mathrm{R_2C{=}O}", "ketone"), (r"\mathrm{RCOOR'}", "ester")))):
        field(c, 0.05, y, 8.6, y + 2.85, colour, tint(colour, 0.93))
        say(c, 0.3, y + 2.45, words, colour, "right")
        say(c, 8.35, y + 2.45, end, "mutedtext", "left")
        for k, (formula, name) in enumerate(items):
            c.label((1.6 + 2.75 * k, y + 1.45), formula, pos="center")
            say(c, 1.6 + 2.75 * k, y + 0.6, name, "mutedtext")
    field(c, 8.85, 0.05, 13.4, 5.9, RIGHT, tint(RIGHT, 0.93))
    say(c, 9.1, 5.5, "are left in peace", RIGHT, "right")
    for y, formula, name in ((4.45, r"\mathrm{R{-}O{-}R}", "ether"), (2.75, r"\mathrm{R_2C{=}CR_2}", "C=C"), (1.05, r"\mathrm{R_2C(OR)_2}", "acetal")):
        c.label((11.1, y), formula, pos="center")
        say(c, 11.1, y - 0.58, name if name != "C=C" else "alkene", "mutedtext")
