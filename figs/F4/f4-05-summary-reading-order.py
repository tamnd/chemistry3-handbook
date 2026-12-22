"""F4, Chapter 5, fig:ske-summary. Four steps from a skeleton to a formula, with vanillin, and the test by the formula."""

from _f4_skel import COUNT, HIDDEN, MARK, PLUS, dots, hidden, page, skeleton, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
MOL = molecules.structure("structures/vanillin.yaml")
H = hidden(MOL)
assert MOL.formula == "C8H8O3" and sum(H.values()) == 7
DOUBLE = [i + 1 for b in MOL.bonds if b.order == 2 for i in (b.a, b.b)]


@figure("f4-05-summary-reading-order", size=(FULL, 2.5), aspect="auto", kind="map",
        alt="Four panels with the skeleton of vanillin, joined by arrows. 1: a dot on each corner and end, 8 carbons. 2: the number of hidden "
            "hydrogens on each carbon, 7. 3: the letters, three O and one H. 4: the rings and double lines in colour, 5. Below: C8H8O3, and the "
            "test (16 + 2 minus 8) / 2 = 5.")
def summary_reading_order(c):
    page(c, FULL, 2.5)
    heads = (("1. ends, corners", COUNT, "8 C"), ("2. hidden H", PLUS, "7 H"), ("3. letters", "#B91C1C", "3 O and 1 H"),
             ("4. rings, doubles", MARK, "1 + 4 = 5"))
    for k, (head, colour, words) in enumerate(heads):
        x = 1.6 + 3.36 * k
        c.rounded_rect(x - 1.5, 1.85, x + 1.5, 6.2, 0.12, fill=tint(colour, 0.94), color=colour, width=1.0)
        c.text((x, 5.8), r"\strut " + head, color=colour)
        c.text((x, 2.25), r"\strut " + words, color=colour)
        d = skeleton(c, MOL, (x, 4.05), bond=0.58, **({"highlight": sorted(set(DOUBLE))} if k == 3 else {}))
        if k == 0:
            dots(c, d, list(H), COUNT, r=0.11)
        elif k == 1:
            for n, h in H.items():
                c.circle(d.atom(n), 0.17, n=40, fill=HIDDEN[h], color="white", width=1.0)
                c.text(d.atom(n), str(h), color="white", size="scriptsize", tick=True)
        if k < 3:
            c.arrow((x + 1.51, 4.05), (x + 1.85, 4.05), color="muted", width=1.2)
    c.label((1.7, 0.85), r"\mathrm{C_8H_8O_3}", pos="center")
    c.text((2.75, 0.85), r"\strut asks for", pos="right", gap=0, color="mutedtext")
    c.label((4.4, 0.85), r"\tfrac{1}{2}(2\cdot 8 + 2 - 8) = 5", pos="right", gap=0)
    c.text((7.9, 0.85), r"\strut the drawing has 5", pos="right", gap=0, color=MARK)
