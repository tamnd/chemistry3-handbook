"""E3, Chapter 5, the molecules: who can begin, the three stations with their arrows, the Strecker reaction and what comes out of it."""

from _e3_05 import (
    ACID,
    FULL,
    INK,
    NITRO,
    SUGAR,
    WATER,
    WRONG,
    bent,
    draw,
    figure,
    page,
    sk,
    spot,
    tint,
    words,
)

PALE = "mutedtext"


@figure("e3-05-open-end-of-a-sugar", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Glucose as a ring, as an open chain, and sucrose. The open chain has a red spot on carbon 1, which holds a CH=O group. The ring has an ochre "
            "spot on carbon 1, between two oxygen atoms. Sucrose has two ochre spots, on both sides of the oxygen atom that links its two rings.")
def open_end(c):
    """E3, Chapter 5, fig:mad-open-end."""
    page(c, FULL, 2.5)
    a = sk(c, "beta-d-glucose", 1.95, 3.7, 0.52)
    b = sk(c, "glucose-open", 6.3, 3.7, 0.52)
    d = sk(c, "sucrose", 11.1, 3.7, 0.52)
    spot(c, a(5), SUGAR, 0.2)
    spot(c, b(1), WRONG, 0.2)
    spot(c, d(4), SUGAR, 0.2)
    spot(c, d(8), SUGAR, 0.2)
    c.arrow((3.55, 3.95), (4.25, 3.95), color=INK, width=1.0)
    c.arrow((4.25, 3.65), (3.55, 3.65), color=INK, width=1.0)
    words(c, 1.95, 1.05, "ring")
    words(c, 1.95, 0.6, "carbon 1 is hidden", color=PALE)
    words(c, 6.3, 1.05, "open chain")
    words(c, 6.3, 0.6, "an amine can attack", color=WRONG)
    words(c, 11.1, 1.05, "sucrose")
    words(c, 11.1, 0.6, "both are locked", color=PALE)


@figure("e3-05-check-which-can", size=(FULL, 3.5), aspect="auto", kind="structure",
        alt="Four sugars with the letters A to D. A is one ring. B is a ring of six and a ring of five, linked through an oxygen atom. "
            "C and D are two rings of six each, linked through an oxygen atom.")
def which(c):
    """E3, Chapter 5, fig:mad-which-can."""
    page(c, FULL, 3.5)
    for name, x, y, t in (("beta-d-glucose", 3.3, 6.6, "A"), ("sucrose", 9.9, 6.6, "B"), ("maltose", 3.3, 2.15, "C"), ("trehalose", 9.9, 2.15, "D")):
        sk(c, name, x, y, 0.52)
        words(c, x - 2.75, y + 1.4, rf"\textbf{{{t}}}")


# The places of the atoms in bonds, for the first three molecules: 1, 2 and 3 are carbon atoms of the sugar, 5 is nitrogen, 6 the rest of the amine.
def names(*r):
    return {k: v for k, v in {3: "R", 6: "R'"}.items() if k in r}


@figure("e3-05-imine-forms", size=(FULL, 2.45), aspect="auto", kind="mechanism",
        alt="Left, an arrow goes from the pair of nitrogen of R prime NH2 to carbon 1 of the aldehyde, and one from the C=O bond to oxygen. Middle, carbon 1 "
            "holds NH-R prime and OH2 with a plus charge; an arrow goes from the pair of nitrogen to the C-N bond, and one from the C-O bond to oxygen. "
            "Right, the imine R-CH=N-R prime, with water beside it.")
def imine(c):
    """E3, Chapter 5, fig:mad-imine-forms."""
    page(c, FULL, 2.45)
    draw(c, "[CH3:3][C:1]([H:11])=[O:2].[NH2:5][CH3:6]", {3: (-0.87, -0.5), 1: (0, 0), 11: (0.87, -0.5), 2: (0, 1), 5: (1.55, 0.9), 6: (2.4, 1.4)},
             2.15, 3.6, names(3, 6), {5: NITRO}, (5, 2), (((5,), (5, 1)), ((1, 2), (2,))), 0.95, (1,), {5: "down"})
    draw(c, "[CH3:3][C:1]([H:11])([OH2+:2])[NH:5][CH3:6]", {3: (-0.87, -0.5), 1: (0, 0), 11: (0, -1), 2: (0, 1), 5: (0.95, 0.35), 6: (1.8, -0.15)},
             6.85, 3.6, names(3, 6), {5: NITRO}, (5,), (((5,), (1, 5)), ((1, 2), (2,))), 0.95, (1,), {5: "up"})
    draw(c, "[CH3:3][C:1]([H:11])=[N:5][CH3:6]", {3: (-0.87, -0.5), 1: (0, 0), 11: (0, 1), 5: (0.87, -0.5), 6: (1.74, 0)},
             11.35, 3.4, names(3, 6), {5: NITRO}, (5,), (), 0.95, (1,), {})
    for x, over, under in ((4.45, "protons", "move"), (9.0, "", "")):
        c.arrow((x - 0.4, 3.55), (x + 0.4, 3.55), color=INK, width=1.0)
        c.arrow((x + 0.4, 3.35), (x - 0.4, 3.35), color=INK, width=1.0)
        if over:
            words(c, x, 3.95, over, color=PALE)
            words(c, x, 3.0, under, color=PALE)
    bent(c, (8.75, 3.75), (9.75, 5.1), -0.16, WATER)
    words(c, 10.2, 5.25, r"H\textsubscript{2}O", color=WATER)
    words(c, 2.15, 1.15, "open sugar and amine")
    words(c, 6.85, 1.15, "both on carbon 1")
    words(c, 11.35, 1.15, "imine")
    words(c, 6.85, 0.6, "every step can go back", color=PALE)


@figure("e3-05-amadori-shift", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Left, the imine with a proton on nitrogen. A water molecule takes the hydrogen atom of carbon 2, its bond becomes the double bond from carbon 1 to "
            "carbon 2, and the C=N electrons go to nitrogen. Middle, a C=C bond with OH on carbon 2; an arrow goes from the oxygen pair to the C-O bond and one "
            "from the C=C bond to a proton at carbon 1. Right, the Amadori product with C=O at carbon 2 and CH2 at carbon 1.")
def amadori(c):
    """E3, Chapter 5, fig:mad-amadori-shift."""
    page(c, FULL, 2.75)
    a = draw(c, "[CH3:3][C:2]([OH:4])([H:12])[C:1]([H:11])=[N+:5]([H:15])[CH3:6].[OH2:20]",
             {3: (-0.87, -0.5), 2: (0, 0), 4: (-0.35, 0.94), 12: (0.1, -1), 1: (0.95, 0.45), 11: (0.95, 1.45), 5: (1.85, -0.1), 15: (1.85, -1.05), 6: (2.75, 0.4), 20: (-0.85, -1.75)},
             2.65, 3.95, names(3, 6), {5: NITRO, 20: WATER}, (20,), (((20,), (20, 12)), ((2, 12), (1, 2)), ((1, 5), (5,))), 0.88, (1, 2), {4: "left", 20: "left"})
    b = draw(c, "[CH3:3][C:2]([OH:4])=[C:1]([H:11])[NH:5][CH3:6].[H+:21]",
             {3: (-0.87, -0.5), 2: (0, 0), 4: (0, 1), 1: (0.87, -0.5), 11: (0.87, -1.4), 5: (1.74, 0), 6: (2.6, -0.5), 21: (1.35, 1.1)},
             7.2, 3.95, names(3, 6), {5: NITRO}, (4,), (((4,), (2, 4)), ((1, 2), (1, 21))), 0.88, (1, 2), {4: "left", 5: "up"})
    d = draw(c, "[CH3:3][C:2](=[O:4])[CH2:1][NH:5][CH3:6]", {3: (-0.87, -0.5), 2: (0, 0), 4: (0, 1), 1: (0.95, -0.5), 5: (1.85, 0), 6: (2.7, -0.5)},
             11.5, 3.95, names(3, 6), {5: NITRO}, (), (), 0.88, (1, 2), {5: "up", 1: "down"})
    c.arrow((4.6, 3.95), (5.3, 3.95), color=INK, width=1.0)
    c.arrow((9.2, 3.95), (9.85, 3.95), color=INK, width=1.0)
    words(c, 2.55, 1.15, "imine with a proton")
    words(c, 7.2, 1.15, "restless C=C bond")
    words(c, 11.55, 1.15, "Amadori product")
    for at, one, two in ((a, (0.28, 0.12), (-0.3, 0.02)), (b, (0.0, 0.33), (-0.28, 0.12)), (d, (0.0, 0.35), (0.0, -0.36))):
        for n, (dx, dy) in ((1, one), (2, two)):
            q = at(n)
            words(c, q[0] + dx, q[1] + dy, f"{n}", color=SUGAR, size="footnotesize")


REST = "[CH:3]([OH:7])[CH:8]([OH:9])[CH:10]([OH:13])[CH2:14][OH:16]"
TAIL = "[CH2:6][C:17](=[O:18])[OH:19]"
CHAIN = {3: (-0.87, -0.5), 7: (-0.87, -1.5), 8: (-1.74, 0), 9: (-1.74, 1), 10: (-2.6, -0.5), 13: (-2.6, -1.5), 14: (-3.46, 0), 16: (-4.33, -0.5)}


@figure("e3-05-check-find-the-amadori", size=(FULL, 3.55), aspect="auto", kind="structure",
        alt="Three molecules with the letters A to C, each with a chain of six carbon atoms and the nitrogen of glycine. A has a C=O group at the second "
            "carbon atom. B has a C=N bond. C has a C=C bond with an OH group on it.")
def find(c):
    """E3, Chapter 5, fig:mad-find-the-amadori."""
    page(c, FULL, 3.55)
    xy = CHAIN | {2: (0, 0), 4: (0, 1), 1: (0.87, -0.5), 5: (1.74, 0), 6: (2.6, -0.5), 17: (3.46, 0), 18: (3.46, 1), 19: (4.33, -0.5)}
    for k, (t, s) in enumerate((("A", f"[C:2](=[O:4])({REST})[CH2:1][NH:5]{TAIL}"), ("B", f"[CH:2]([OH:4])({REST})[CH:1]=[N:5]{TAIL}"),
                                ("C", f"[C:2]([OH:4])({REST})=[CH:1][NH:5]{TAIL}"))):
        y = 7.45 - 2.95 * k
        draw(c, s, xy, 7.2, y, bond=0.78)
        words(c, 1.6, y + 0.4, rf"\textbf{{{t}}}")


@figure("e3-05-strecker", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Left, the imine of an amino acid and a dicarbonyl. Arrows go from the oxygen of the acid group to its C-O bond, from the C-C bond to the C=N bond, "
            "and from the C=N bond to the next carbon atom. Middle, the double bond lies between nitrogen and the carbon atom with the side chain R. "
            "Right, the aldehyde R-CH=O and an amine with a C=O group.")
def strecker(c):
    """E3, Chapter 5, fig:mad-strecker."""
    page(c, FULL, 2.75)
    draw(c, "[CH3:3][CH:1]([C:7](=[O:8])[O-:9])[N:5]=[C:10]([CH3:11])[C:12](=[O:13])[CH3:14]",
         {3: (-0.87, -0.5), 1: (0, 0), 7: (0, 1), 8: (-0.87, 1.5), 9: (0.87, 1.5), 5: (0.87, -0.5), 10: (1.74, 0), 11: (1.74, 1), 12: (2.6, -0.5), 13: (2.6, -1.5), 14: (3.46, 0)},
         2.55, 4.05, {3: "R"}, {5: NITRO, 7: ACID, 8: ACID, 9: ACID}, (9,), (((9,), (7, 9)), ((1, 7), (1, 5)), ((5, 10), (10,))), 0.82, (), {})
    draw(c, "[CH3:3][C:1]([H:21])=[N:5][CH:10]([CH3:11])[C:12](=[O:13])[CH3:14]",
         {3: (-0.87, -0.5), 1: (0, 0), 21: (0, 1), 5: (0.87, -0.5), 10: (1.74, 0), 11: (1.74, 1), 12: (2.6, -0.5), 13: (2.6, -1.5), 14: (3.46, 0)},
         7.6, 3.75, {3: "R"}, {5: NITRO}, (), (), 0.82)
    draw(c, "[CH3:3][C:1]([H:21])=[O:22]", {3: (-0.87, -0.5), 1: (0, 0), 21: (0, 1), 22: (0.87, -0.5)}, 11.9, 5.2, {3: "R"}, {22: WRONG}, (), (), 0.82)
    draw(c, "[NH2:5][CH:10]([CH3:11])[C:12](=[O:13])[CH3:14]", {5: (0.87, -0.5), 10: (1.74, 0), 11: (1.74, 1), 12: (2.6, -0.5), 13: (2.6, -1.5), 14: (3.46, 0)},
         11.9, 2.65, None, {5: NITRO}, (), (), 0.72, (), {5: "left"})
    c.arrow((4.75, 3.75), (5.5, 3.75), color=INK, width=1.0)
    bent(c, (4.9, 3.85), (5.5, 5.15), -0.14, ACID)
    words(c, 5.65, 5.4, r"CO\textsubscript{2}", color=ACID)
    c.arrow((9.55, 3.75), (10.25, 3.75), color=INK, width=1.0)
    bent(c, (9.3, 5.1), (9.85, 3.9), -0.12, WATER)
    words(c, 9.2, 5.4, r"H\textsubscript{2}O", color=WATER)
    words(c, 2.55, 0.65, "the acid group leaves")
    words(c, 7.6, 0.65, "the double bond has moved")
    words(c, 11.9, 0.65, "aldehyde and amine")


SIDE = {
    "leucine": ("[CH2:3][CH:4]([CH3:6])[CH3:7]", {3: (-0.87, -0.5), 4: (-1.74, 0), 6: (-2.6, -0.5), 7: (-1.74, 1)}, (3, 4, 6, 7), "3-methylbutanal", "malt"),
    "isoleucine": ("[CH:3]([CH3:4])[CH2:6][CH3:7]", {3: (-0.87, -0.5), 4: (-0.87, -1.5), 6: (-1.74, 0), 7: (-2.6, -0.5)}, (3, 4, 6, 7), "2-methylbutanal", "malt"),
    "methionine": ("[CH2:3][CH2:4][S:6][CH3:7]", {3: (-0.87, -0.5), 4: (-1.74, 0), 6: (-2.6, -0.5), 7: (-3.46, 0)}, (3, 4, 6, 7), "methional", "baked potato"),
    "phenylalanine": ("[CH2:3][c:4]1[cH:6][cH:7][cH:8][cH:9][cH:10]1",
                      {3: (-0.87, -0.5), 4: (-1.74, 0), 6: (-1.74, 1), 7: (-2.6, 1.5), 8: (-3.46, 1), 9: (-3.46, 0), 10: (-2.6, -0.5)}, (3, 4, 6, 7, 8, 9, 10),
                      "phenylacetaldehyde", "flowers"),
}


@figure("e3-05-one-amino-acid-one-smell", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Four rows. Leucine gives 3-methylbutanal, which smells of malt. Isoleucine gives 2-methylbutanal, malt too. Methionine gives methional, baked "
            "potato. Phenylalanine gives phenylacetaldehyde, flowers. In each row the side chain on a green field is the same on both sides.")
def four(c):
    """E3, Chapter 5, fig:mad-four-aldehydes."""
    page(c, FULL, 3.6)
    green = tint("#15803D", 0.78)
    for k, (name, (s, xy, field, out, nose)) in enumerate(SIDE.items()):
        y = 8.0 - 2.2 * k - (0.15 if k == 3 else 0)
        words(c, 0.1, y, name, pos="right")
        head = {1: (0, 0), 5: (0, 1), 20: (0.87, -0.5), 21: (0.87, -1.5), 22: (1.74, 0)}
        a = draw(c, f"[CH:1]([NH2:5])({s})[C:20](=[O:21])[OH:22]", xy | head, 4.45, y, colours={5: NITRO}, bond=0.55)
        b = draw(c, f"[CH:1](=[O:22])({s})", xy | {1: (0, 0), 22: (0.87, -0.5)}, 9.1, y, colours={22: WRONG}, bond=0.55)
        for at in (a, b):
            for n in field:
                c.circle(tuple(at(n)), 0.27, fill=green, color=None, layer=0)
        c.arrow((6.5, y), (7.15, y), color=INK, width=1.0)
        words(c, 13.4, y + 0.24, out, pos="left", color=PALE)
        words(c, 13.4, y - 0.24, nose, pos="left")


@figure("e3-05-asparagine-to-acrylamide", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Asparagine on the left and acrylamide on the right. The amide group and the two carbon atoms beside it lie on the same coloured field in both. "
            "The acid group leaves as carbon dioxide and the other amino group leaves too.")
def asparagine(c):
    """E3, Chapter 5, fig:mad-asparagine."""
    page(c, FULL, 2.1)
    xy = {5: (-0.87, -0.5), 2: (0, 0), 3: (0, 1), 4: (0.87, -0.5), 1: (1.74, 0), 6: (1.74, 1), 20: (2.6, -0.5), 21: (2.6, -1.5), 22: (3.46, 0)}
    a = draw(c, "[NH2:5][C:2](=[O:3])[CH2:4][CH:1]([NH2:6])[C:20](=[O:21])[OH:22]", xy, 2.75, 3.15, colours={20: ACID, 21: ACID, 22: ACID, 6: NITRO}, bond=0.78)
    b = draw(c, "[NH2:5][C:2](=[O:3])[CH:4]=[CH2:1]", xy, 10.9, 3.15, bond=0.78)
    for at in (a, b):
        for n in (5, 2, 3, 4, 1):
            c.circle(tuple(at(n)), 0.34, fill=tint(SUGAR, 0.72), color=None, layer=0)
    c.arrow((5.1, 3.15), (8.6, 3.15), color=INK, width=1.2)
    words(c, 6.85, 3.6, "a sugar, above 120 °C, dry")
    words(c, 6.85, 2.65, r"CO\textsubscript{2} leaves", color=ACID)
    words(c, 6.85, 2.2, "the amino group leaves", color=NITRO)
    words(c, 2.75, 0.8, "asparagine")
    words(c, 10.9, 0.8, "acrylamide")

