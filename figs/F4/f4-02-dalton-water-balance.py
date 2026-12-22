"""F4, Chapter 2, fig:sym-water-balance. One analysis of water, and an atom of oxygen that weighs 8 or 16 atoms of hydrogen."""

from _f4_signs import MARK, MINUS, STRUT, TABLE, page

from chb.figlib import FULL, figure
from chb.figlib import elements as el

H, O = (float(TABLE[s]["weight"]["abridged"]) for s in "HO")
ONE, TWO = O / H, O / (2 * H)                  # how many atoms of hydrogen weigh as much as one of oxygen, in H2O; as HO
assert (round(ONE), round(TWO)) == (16, 8)
MEASURED = O / (2 * H)                         # grams of oxygen for one gram of hydrogen in water
assert f"{MEASURED:.2f}" == f"{TWO:.2f}" == "7.94"


@figure("f4-02-dalton-water-balance", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Two balances in level. On both the left pan has one atom of oxygen. If water is HO, eight atoms of hydrogen on the right "
            "pan hold it. If water is H2O, sixteen atoms of hydrogen are needed.")
def dalton_water_balance(c):
    page(c, FULL, 2.0)
    for x, words, tex, n, colour in ((3.4, "if water is", r"\mathrm{HO}", 8, MINUS), (10.06, "if water is", r"\mathrm{H_2O}", 16, MARK)):
        c.text((x + 0.35, 4.6), STRUT + words, pos="left", gap=0)
        c.label((x + 0.5, 4.6), tex, pos="right", gap=0, color=colour)
        c.polygon([(x - 0.4, 0.75), (x + 0.4, 0.75), (x, 2.1)], fill="white", width=1.2)
        c.segment((x - 1.9, 2.1), (x + 1.9, 2.1), width=2.2)
        for side in (-1, 1):
            m = x + 1.75 * side
            c.segment((m, 2.1), (m, 2.35), width=1.2)
            c.path([(m - 1.1, 2.55), (m - 0.95, 2.35), (m + 0.95, 2.35), (m + 1.1, 2.55)], width=1.6)
        el.atom(c, (x - 1.75, 2.93), "O", r=0.55)
        for k in range(n):
            el.atom(c, (x + 1.75 - 0.6 + 0.4 * (k % 4), 2.57 + 0.4 * (k // 4)), "H", r=0.2)
        c.text((x, 0.3), STRUT + f"one O weighs as much as {n} H")
