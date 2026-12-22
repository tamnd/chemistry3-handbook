"""F4, Chapter 4, fig:cpx-order. Cards for the ligands: the counting words are folded down, and the letters give the order."""

from _f4_complex import HUE
from _f4_tags import COUNT, MARK, page, tag, tint

from chb.figlib import FULL, figure

COLOURS = "real"
W = {"ammine": 1.45, "aqua": 1.05, "chlorido": 1.6}
SETS = ((r"\mathrm{[CoCl_2(NH_3)_4]^+}", (("di", "chlorido", "Cl"), ("tetra", "ammine", "NH3"))),
        (r"\mathrm{[CoCl(H_2O)(NH_3)_4]^{2+}}", (("", "chlorido", "Cl"), ("", "aqua", "H2O"), ("tetra", "ammine", "NH3"))))
assert [w[1] for w in sorted(SETS[1][1], key=lambda w: w[1])] == ["ammine", "aqua", "chlorido"]


@figure("f4-04-order-of-letters", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two complexes. The first has the cards chlorido, with di folded down, and ammine, with tetra folded down. By the "
            "letters ammine comes first: tetraamminedichlorido. The second has chlorido, aqua and ammine. By the letters it "
            "is ammine, aqua, chlorido: tetraammineaquachlorido.")
def order_of_letters(c):
    page(c, FULL, 2.55)
    for k, (sym, cards) in enumerate(SETS):
        y = 4.6 - 3.0 * k
        c.label((0.1, y + 1.25), sym, pos="right", gap=0)
        x = 0.1
        for count, name, kind in cards:
            tag(c, x, y, rf"\textbf{{{name[:2] if len(cards) == 3 else name[0]}}}{name[2 if len(cards) == 3 else 1:]}", W[name], HUE[kind])
            if count:
                c.polygon([(x + 0.1, y - 0.03), (x + 1.05, y - 0.03), (x + 1.2, y - 0.5), (x + 0.25, y - 0.5)],
                          fill=tint(COUNT, 0.9), color="muted", width=0.6)
                c.text((x + 0.66, y - 0.27), count, color="muted", size="small")
            x += W[name] + 0.2
        c.arrow((5.15, y + 0.31), (6.0, y + 0.31), width=1.0)
        c.text((5.55, y + 0.62), "sort", color="muted", size="small")
        x = 6.3
        for count, name, kind in sorted(cards, key=lambda w: w[1]):
            if count:
                x = tag(c, x, y, count, {"di": 0.6, "tetra": 1.0}[count], COUNT)
            x = tag(c, x, y, name, W[name], HUE[kind])
        c.text((6.3, y + 1.25), r"\strut " + ("a before c" if k == 0 else "am before aq, a before c"), pos="right", gap=0, color=MARK)
