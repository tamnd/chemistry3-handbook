"""F4, Chapter 2, fig:sym-reader. Four formulas cut into symbols by one rule: a capital letter begins a new symbol."""

from _f4_signs import COUNT, MARK, NAME, STRUT, cut, page, tag

from chb.figlib import FULL, figure

FORMULAS = ("NaHCO3", "CoCO3", "SnO2", "C9H8O4")


@figure("f4-02-symbol-reader", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four formulas cut into tags. NaHCO3 gives Na, H, C and O with 3: sodium, hydrogen, carbon, oxygen. CoCO3 gives Co, C and O "
            "with 3: cobalt, carbon, oxygen. SnO2 gives Sn and O with 2: tin, oxygen. C9H8O4 gives C with 9, H with 8 and O with 4.")
def symbol_reader(c):
    page(c, FULL, 2.55)
    for k, f in enumerate(FORMULAS):
        y = 5.55 - 1.6 * k
        c.text((0.1, y + 0.31), r"\texttt{" + f + "}", pos="right", gap=0)
        c.arrow((2.1, y + 0.31), (2.85, y + 0.31), color="muted")
        x = 3.15
        for s, n in cut(f):
            end = tag(c, x, y, s, 0.95, MARK)
            c.text(((x + end) / 2, y - 0.28), STRUT + NAME[s], color=MARK)
            if n > 1:
                c.text((end + 0.08, y + 0.31), STRUT + rf"{n} times", pos="right", gap=0, color=COUNT)
            x += 2.6
