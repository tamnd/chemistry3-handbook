"""S14, Chapter 2, fig:giv-charge-from-the-group. The charge of the ion for some elements of the main groups."""

from _s14_02 import MINUS, PLUS, STRUT, page, tint

from chb.figlib import FILL, FULL, figure

W, H = 0.98, 0.72
ROWS = (("Li", "Be", "B", "C", "N", "O", "F", "Ne"), ("Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"),
        ("K", "Ca", "Ga", "Ge", "As", "Se", "Br", "Kr"), ("Rb", "Sr", "In", "Sn", "Sb", "Te", "I", "Xe"))
ION = {"Li": "Li^+", "Na": "Na^+", "K": "K^+", "Rb": "Rb^+", "Mg": "Mg^{2+}", "Ca": "Ca^{2+}", "Sr": "Sr^{2+}", "Al": "Al^{3+}",
       "O": "O^{2-}", "S": "S^{2-}", "F": "F^-", "Cl": "Cl^-", "Br": "Br^-", "I": "I^-", "Se": "Se^{2-}", "Te": "Te^{2-}"}


@figure("s14-02-charge-from-the-group", size=(FULL, 1.55), kind="periodic-table",
        alt="A part of the periodic table, rows two to five. First column: Li, Na, K and Rb with one plus. Second column: Mg, Ca and Sr with 2 plus. Al has 3 plus. "
            "O, S, Se and Te have 2 minus. F, Cl, Br and I have one minus. Ne, Ar, Kr and Xe form no ion. The columns between are grey.")
def charge_from_the_group(c):
    page(c, FULL, 1.55)
    top, x0, gap = 3.35, 0.15, 5.25
    left = [x0 + W * k + (gap if k > 1 else 0) for k in range(8)]
    for k, (words, colour) in enumerate((("+", PLUS), ("2+", PLUS), ("3+", PLUS), ("", None), ("", None), ("2-", MINUS), ("-", MINUS), ("", None))):
        if words:
            c.label((left[k] + W / 2, top + 0.32), words, pos="center", color=colour)
    c.text((left[7] + W / 2, top + 0.32), STRUT + "no ion", size="footnotesize", color="mutedtext")
    for i, row in enumerate(ROWS):
        for k, name in enumerate(row):
            x, y = left[k], top - H * (i + 1)
            colour = (PLUS if k < 3 else MINUS) if name in ION else None
            box = [(x, y), (x + W, y), (x + W, y + H), (x, y + H)]
            grey = colour is None and k != 7 and name != "Be"
            c.path(box, closed=True, color="white", width=1.2, fill=tint(colour, 0.84) if colour else ("#D5D9DE" if grey else "#F3F4F6"), layer=FILL)
            c.label((x + W / 2, y + H / 2), rf"\mathrm{{{ION.get(name, name)}}}", pos="center", color=colour or "mutedtext", size="footnotesize")
    a, b = x0 + 2 * W, x0 + 2 * W + gap
    c.path([(a, top - 4 * H), (b, top - 4 * H), (b, top - 2 * H), (a, top - 2 * H)], closed=True, color="white", width=1.2, fill="#D5D9DE", layer=FILL)
    c.text(((a + b) / 2, top - 2.65 * H), STRUT + "the metals in the middle:", size="footnotesize", color="mutedtext")
    c.text(((a + b) / 2, top - 3.3 * H), STRUT + "ask for the name of the salt", size="footnotesize", color="mutedtext")
