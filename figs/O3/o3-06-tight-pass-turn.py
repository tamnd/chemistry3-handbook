"""O3, Chapter 6: tight pass turn."""

from _o3_06 import page, sn2_pass, solid, words

from chb.figlib import FULL, figure


@figure("o3-06-tight-pass-turn", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="The pass of hydroxide with bromomethane, seen from two sides. From the side: oxygen, carbon and bromine on one line with two dotted half bonds, and three hydrogen atoms in a plane between them. Nearly "
            "along the line: oxygen stands in front, and only narrow gaps between the hydrogen atoms are left.")
def tight_pass_turn(c):
    page(c, FULL, 2.4)
    solid(c, *sn2_pass(), 3.7, 3.35, 1.15, -15, 10)
    solid(c, *sn2_pass(), 10.6, 3.35, 1.15, 70, 14)
    words(c, 3.7, 0.7, "from the side")
    words(c, 10.6, 0.7, "nearly along the line of the half bonds")
