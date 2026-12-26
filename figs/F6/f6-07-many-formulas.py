"""F6, Chapter 7, fig:krl-many-formulas. Eight of the nineteen formulas for acetic acid in the textbook of 1861, C = 6 and O = 8."""

from _f6_07 import FULL, GREY, INK, SOURCE, W, card, figure, page, say

import re


# as printed, on one line, and the atoms of all pieces together as strings that can be added
LIST = (("Longchamp", r"C$_4$H$_3$O$_2$ + HO$_2$", "C4H3O2 HO2", False), ("Graham", r"C$_4$H + H$_3$O$_4$", "C4H H3O4", False),
        ("Berzelius", r"C$_2$O$_3$ + C$_2$H$_3$ + HO", "C2O3 C2H3 HO", False), ("Kolbe", r"HO.(C$_2$H$_3$)C$_2$,O$_3$", "HO C2H3 C2O3", False),
        ("Schischkoff", r"$\{$C$_4$H$_3$,H$\}$ O$_4$", "C4H3 H O4", True), ("Wurtz", r"$\{$C$_2$(C$_2$H$_3$)O$_2$,H$\}$ O$_2$", "C2 C2H3 O2 H O2", True),
        ("Mendius", r"$\{$C$_2$H$_3$(C$_2$O$_2$),H$\}$ O$_2$", "C2H3 C2O2 H O2", True), ("Persoz", r"(C$_2$$\{$H$_3$/CO$\}$ + CO$_2$) + HO", "C2 H3 CO CO2 HO", True))


def count(pieces):
    out = {}
    for name, n in re.findall(r"([CHO])(\d*)", pieces):
        out[name] = out.get(name, 0) + int(n or 1)
    return out


assert all(count(p) == {"C": 4, "H": 4, "O": 4} for _, _, p, _ in LIST)
assert 4 * 6 + 4 * 1 + 4 * 8 == 60


@figure("f6-07-many-formulas", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Eight cards, each with a name and a formula for the acid in vinegar. Longchamp, Graham, Berzelius, Kolbe; and, marked "
            "in blue as names on the list of the congress, Schischkoff, Wurtz, Mendius and Persoz. The brackets and plus signs "
            "are different on each card. The sum is 4 C, 4 H and 4 O on all of them.")
def many_formulas(c):
    page(c, FULL, 2.75)
    for k, (name, formula, _, there) in enumerate(LIST):
        col, row = k // 4, k % 4
        x0, y1 = 0.05 + 6.78 * col, 6.0 - 1.33 * row
        ink = SOURCE if there else GREY
        card(c, x0, y1 - 1.18, x0 + 6.58, y1, ink)
        say(c, x0 + 0.25, y1 - 0.59, rf"\textbf{{{name}}}", pos="right", color=ink if there else INK)
        say(c, x0 + 2.45, y1 - 0.59, formula, pos="right", size="normalsize")
    say(c, 0.05, 6.5, "from the list", pos="right", color=GREY)
    say(c, 6.83, 6.5, "from the list, and in the hall of 1860", pos="right", color=SOURCE)
    say(c, W / 2, 0.3, "each line has 4 C, 4 H and 4 O, and 60 parts together", color=INK)
