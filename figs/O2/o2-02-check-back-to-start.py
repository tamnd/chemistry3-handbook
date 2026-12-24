"""O2, Chapter 2, fig:add-check-back. Four frames of the way from the acetal back to the aldehyde, in no order. The arrows are those of the records."""

from _o2_02 import FULL, card, corner, figure, page, record, st, tag

BACK, LAST = record("acetal-opens-in-acid"), record("hemiacetal-loses-ethanol")
H = 3.6


@figure("o2-02-check-back-to-start", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames. A: water gives a pair to the carbon atom of the cation with one OR group. B: an oxygen atom of the acetal takes a proton. C: the oxygen atom of the OH group "
            "gives a pair, and an ethanol molecule leaves. D: the oxygen atom of an OR group gives a pair, and an ethanol molecule leaves the acetal with a proton.")
def back_to_start(c):
    page(c, FULL, H)
    for k, (letter, m, s) in enumerate((("A", BACK, 3), ("B", BACK, 1), ("C", LAST, 1), ("D", BACK, 2))):
        x0, y0 = 0.05 + 6.75 * (k % 2), 4.6 if k < 2 else 0.05
        card(c, x0, y0, x0 + 6.6, y0 + 4.4)
        tag(c, x0 + 0.4, y0 + 4.0, letter)
        st(c, m, s, x0 + 3.3, y0 + 2.05, bond=0.78)
        corner(c, x0 + 6.5, y0 + 4.3, "acid")
