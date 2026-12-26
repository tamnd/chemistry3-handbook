"""B2, Chapter 12: from the acid to the sugar in two steps."""

from _b2_12 import ELECTRON, PHOSPHATE, adp, arrow, atp, bow, lines, page, phosphate, stem, tray, words

from chb.figlib import FULL, figure

H = 2.4
P = "OPO₃²⁻"


@figure("b2-12-down-to-sugar", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three molecules in a row. The acid with COO- at its end. An arrow with ATP going to ADP leads to the acid with a phosphate at the end. An arrow with NADPH going to NADP+ and a "
            "phosphate leaving leads to the sugar with CHO at its end.")
def down(c):
    page(c, FULL, H)
    top, hi = 4.0, 0.95
    for x, end, name, ink in ((0.75, ("⁻OO", ""), ["3-phospho-", "glycerate"], "ink"), (5.55, ("O", P), ["with a phosphate", "at the end"], PHOSPHATE),
                              (11.2, ("O", "H"), ["glyceraldehyde", "3-phosphate"], ELECTRON)):
        stem(c, x, top, (("", ""), ("H", "OH"), ("", "H₂" + P)), (1, 1), hi)
        if x > 5:
            words(c, x - 0.5, top + 0.4, "O")
            for s in (-0.04, 0.04):
                c.segment((x - 0.13 + s, top + 0.17 + s), (x - 0.36 + s, top + 0.32 + s), color="ink", width=1.0)
            c.segment((x + 0.13, top + 0.12), (x + 0.32, top + 0.24), color="ink", width=1.0)
            words(c, x + 0.36, top + 0.36, end[1], ink, "right")
        else:
            words(c, x + 0.14, top, "OO⁻", pos="right")
        lines(c, x + 0.55, 0.95, name, "mutedtext")
    for a, b in ((2.75, 4.35), (8.1, 9.9)):
        arrow(c, (a, 2.75), (b, 2.75), "ink", 1.4)
    bow(c, (2.95, 3.95), (4.15, 3.95), -0.85, "mutedtext", 1.0)
    atp(c, 2.85, 4.3, 0.26, "")
    words(c, 2.8, 4.8, "ATP")
    adp(c, 4.3, 4.3, 0.26, "")
    words(c, 4.35, 4.8, "ADP")
    bow(c, (8.35, 3.95), (9.6, 3.95), -0.85, "mutedtext", 1.0)
    tray(c, 8.25, 4.3, True, False, 0.24, "")
    words(c, 8.2, 4.8, "NADPH")
    tray(c, 9.75, 4.3, False, False, 0.24, "")
    words(c, 9.8, 4.8, "NADP⁺")
    arrow(c, (9.0, 2.6), (9.0, 2.0), "mutedtext", 1.0)
    phosphate(c, 9.0, 1.8, 0.1)
    words(c, 3.55, 5.6, "pay with ATP", PHOSPHATE)
    words(c, 9.0, 5.6, "bring two electrons", ELECTRON)
