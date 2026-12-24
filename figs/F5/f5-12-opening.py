"""F5, Chapter 12: two numbers and an envelope, the record of salt, the parts of a record, and the way of a number."""

from _f5_12 import BAD, CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, box, card, computer, cross, last_digit, lines, page, row, sheet, tick, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el


@figure("f5-12-opening-two-numbers", size=(FULL, 2.3), kind="drawing",
        alt="A closed jar of water stands at the left. Beside it are two numbers in large type, 7732-18-5 and 7732-81-5, and between them two arrows cross where the digits 1 and 8 changed places. At the right lies an "
            "envelope with a sum in pencil: 8 plus 2 plus 6 plus 12 plus 35 plus 42 is 105.")
def opening(c):
    page(c, FULL, 2.3)
    c.rounded_rect(0.4, 0.9, 2.6, 4.5, 0.3, color="ink", width=1.2, fill="#F8FAFC")
    c.polygon([(0.5, 1.2), (0.75, 1.0), (2.25, 1.0), (2.5, 1.2), (2.5, 3.7), (0.5, 3.7)], fill="#D6E9F8", color="muted", width=0.7)
    c.rounded_rect(0.3, 4.5, 2.7, 5.1, 0.12, color="ink", width=1.0, fill="#94A3B8")
    c.text((1.5, 0.45), STRUT + "water")
    p = 0.36
    for y, words in ((4.35, "7732-18-5"), (1.75, "7732-81-5")):
        box(c, 3.3, y - 0.5, 7.0, y + 0.5, color="muted", fill=PAPER, width=0.8)
        row(c, 3.53, y, words, size="Large", pitch=p, marks={5: CHOSEN, 6: CHOSEN})
    a, b = 3.53 + 5.5 * p, 3.53 + 6.5 * p
    for u, v in ((a, b), (b, a)):
        c.arrow((u, 3.8), (v, 2.32), color=CHOSEN, width=1.6)
    lines(c, 3.35, 3.05, ["one of them"], color=RAW)
    lines(c, 6.15, 3.05, ["is wrong"], color=RAW)
    box(c, 7.7, 0.9, 13.3, 5.0, fill="#FBF3DF", width=1.0)
    c.path([(7.7, 5.0), (10.5, 3.75), (13.3, 5.0)], color="muted", width=0.8)
    c.text((10.5, 2.95), STRUT + r"$8 + 2 + 6 + 12 + 35 + 42$", color=RAW)
    c.text((10.5, 2.0), STRUT + r"$= 105$", color=RAW, size="large")
    c.text((10.5, 0.45), STRUT + "the back of an envelope")
    assert last_digit("7732-18-5")[0] == 8 + 2 + 6 + 12 + 35 + 42 == 105


@figure("f5-12-three-views-record", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of table salt. What you see: a closed jar with white crystals. What the particles do: sodium ions and chloride ions side by side in rows, plus beside minus. What the symbols say: a record with the number "
            "7647-14-5, the formula NaCl, the mass 58.44 gram per mole and a line for the source.")
def three(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.rounded_rect(2.6, 1.6, 7.4, 6.9, 0.5, color="ink", width=1.1, fill="#F8FAFC")
    see.polygon([(2.7, 2.0), (3.1, 1.7), (6.9, 1.7), (7.3, 2.0), (7.3, 4.7), (6.2, 5.1), (4.9, 4.8), (3.6, 5.15), (2.7, 4.8)], fill="#E9ECEF",
                color="muted", width=0.7)
    for x, y in ((3.5, 2.6), (4.6, 2.2), (5.7, 2.9), (6.5, 2.2), (4.1, 3.7), (5.3, 3.9), (6.5, 3.8)):
        see.polygon([(x - 0.22, y - 0.22), (x + 0.22, y - 0.22), (x + 0.22, y + 0.22), (x - 0.22, y + 0.22)], fill="white", color="muted", width=0.6)
    see.rounded_rect(2.4, 6.9, 7.6, 7.8, 0.2, color="ink", width=1.0, fill="#94A3B8")
    see.text((5, 0.75), STRUT + "small white cubes", size=FINE)
    for i in range(4):
        for j in range(3):
            sodium = (i + j) % 2 == 0
            el.atom(do, (1.7 + 2.2 * i, 2.7 + 2.15 * j), "Na" if sodium else "Cl", r=0.76 if sodium else 1.05, charge=1 if sodium else -1, size=FINE)
    do.text((5, 0.75), STRUT + "one plus for one minus", size=FINE)
    symbols.polygon([(0.3, 1.7), (9.7, 1.7), (9.7, 7.9), (0.3, 7.9)], fill=PAPER, color="muted", width=0.8)
    for k, (name, what) in enumerate((("number", "7647-14-5"), ("formula", r"$\mathrm{NaCl}$"), ("mass", "58.44 g/mol"), ("source", "who?"))):
        y = 7.05 - 1.5 * k
        symbols.text((0.6, y), STRUT + name, pos="right", gap=0, size=FINE, color=RAW)
        symbols.text((9.4, y), STRUT + what, pos="left", gap=0, size=FINE, color=CHOSEN if what == "who?" else "ink")
    symbols.text((5, 0.75), STRUT + "what somebody wrote", size=FINE)


@figure("f5-12-anatomy-of-a-record", size=(FULL, 2.9), kind="drawing",
        alt="In the middle stands the value 129.171 with its unit, cubic angstrom. Around it stand seven cards. What it belongs to: the unit cell of ice with four molecules. Condition: missing in the record, 243 kelvin in the paper. "
            "Source: Goto, Hondoh and Mae 1990, page 1412. Date: changed on 27 September 2018. Licence: public domain. Number: entry 1538173. Unit: cubic angstrom.")
def anatomy(c):
    page(c, FULL, 2.9)
    c.rounded_rect(4.5, 3.0, 8.96, 4.4, 0.2, color=CHOSEN, width=2.0, fill=tint(CHOSEN, 0.88))
    c.text((6.0, 3.7), STRUT + r"\textbf{129.171}", size="Large")
    c.text((8.1, 3.7), STRUT + r"Å³", size="Large", color=CHOSEN)
    cards = ((0.05, 5.2, 4.35, 7.2, "what it belongs to", ["the cell of ice,", "4 molecules in it"], None),
             (4.58, 5.2, 8.88, 7.2, "the unit", ["cubic ångström"], None),
             (9.11, 5.2, 13.41, 7.2, "the condition", ["missing here;", "243 K in the paper"], LOST),
             (0.05, 2.7, 4.2, 4.7, "the number", ["entry 1538173"], None),
             (9.26, 2.7, 13.41, 4.7, "the licence", ["public domain"], None),
             (0.05, 0.2, 6.6, 2.2, "the source", ["Goto, Hondoh, Mae: J. Chem.", "Phys. 93, page 1412 (1990)"], GOOD),
             (6.86, 0.2, 13.41, 2.2, "the date", ["changed on 27 September", "2018; read in December 2026"], None))
    for x0, y0, x1, y1, name, words, colour in cards:
        card(c, x0, y0, x1, y1, color=colour or "muted", width=1.6 if colour else 0.9)
        c.text((x0 + 0.25, y1 - 0.4), STRUT + name, pos="right", gap=0, color=colour or RAW)
        lines(c, x0 + 0.25, y1 - 1.0, words, step=0.52)
    cross(c, 12.95, 6.8, color=LOST)
    for p, q in (((2.6, 5.2), (4.9, 4.4)), ((6.73, 5.2), (6.73, 4.4)), ((10.8, 5.2), (8.6, 4.4)), ((4.2, 3.7), (4.5, 3.7)), ((9.26, 3.7), (8.96, 3.7)),
                 ((3.6, 2.2), (5.4, 3.0)), ((9.8, 2.2), (8.0, 3.0))):
        c.segment(p, q, color="muted", width=1.0)


@figure("f5-12-way-of-a-number", size=(FULL, 2.2), kind="drawing",
        alt="A number goes through five hands, from left to right. A paper has 129.171. A person types it, and the 2 and the 9 change places: 192.171. The first database, the second database and your page all have 192.171. The measurement was "
            "made once, and the number was copied four times. The mistake at the second step is marked. All numbers with the mistake are invented.")
def way(c):
    page(c, FULL, 2.2)
    names = ("the paper", "a person types", "database 1", "database 2", "your page")
    values = ("129.171", "192.171", "192.171", "192.171", "192.171")
    for k, (name, value) in enumerate(zip(names, values, strict=True)):
        x = 1.3 + 2.715 * k
        bad = value != "129.171"
        if k == 0:
            sheet(c, x - 0.75, 2.6, k=5)
        elif k == 1:
            c.rounded_rect(x - 1.0, 2.75, x + 1.0, 3.65, 0.1, color="ink", width=1.0, fill="#E2E8F0")
            for i in range(6):
                for j in range(2):
                    c.polygon([(x - 0.86 + 0.29 * i, 2.87 + 0.35 * j), (x - 0.63 + 0.29 * i, 2.87 + 0.35 * j), (x - 0.63 + 0.29 * i, 3.13 + 0.35 * j),
                               (x - 0.86 + 0.29 * i, 3.13 + 0.35 * j)], fill="white", color="muted", width=0.5)
        elif k in (2, 3):
            for j in range(3):
                c.rounded_rect(x - 0.8, 2.65 + 0.5 * j, x + 0.8, 3.1 + 0.5 * j, 0.1, color="ink", width=1.0, fill="#DBEAFE")
        else:
            computer(c, x, 2.5, w=1.9, h=1.4)
        c.text((x, 4.95), STRUT + name, size=FINE)
        c.text((x, 1.95), STRUT + value, color=BAD if bad else GOOD)
        (cross if bad else tick)(c, x, 1.3)
        if k < 4:
            c.arrow((x + 1.08, 3.3), (x + 1.66, 3.3), color="muted", width=1.5)
    c.text((6.73, 0.45), STRUT + "measured once, copied four times (the slip at the second step is invented)", color=RAW)


@figure("f5-12-check-record", size=(FULL, 2.6), kind="drawing",
        alt="Check question. Four invented records. A: boiling point of water, 100, at 101.325 kilopascal, source a table of 2020. B: solubility of salt, 36.0 gram in 100 gram of water, source a paper of 1935. C: density of ice, 0.92 gram per cubic "
            "centimetre at 0 degrees, no source. D: melting point of ice, 273.15 kelvin at 101.325 kilopascal, source a table of 2020.")
def check(c):
    page(c, FULL, 2.6)
    cards = (("A", "boiling point of water", ["100", "at 101.325 kPa", "source: a table of 2020"]),
             ("B", "solubility of salt in water", ["36.0 g in 100 g of water", "", "source: a paper of 1935"]),
             ("C", "density of ice", ["0.92 g/cm³", "at 0 °C", ""]),
             ("D", "melting point of ice", ["273.15 K", "at 101.325 kPa", "source: a table of 2020"]))
    for k, (letter, name, words) in enumerate(cards):
        x0, y0 = 0.05 + 6.78 * (k % 2), 3.4 - 3.3 * (k // 2)
        card(c, x0, y0, x0 + 6.58, y0 + 3.1, fill="#FBFCFD")
        c.text((x0 + 0.3, y0 + 2.6), STRUT + r"\textbf{" + letter + "}", pos="right", gap=0, color=CHOSEN)
        c.text((x0 + 0.85, y0 + 2.6), STRUT + name, pos="right", gap=0)
        for i, w in enumerate(words):
            if w:
                c.text((x0 + 0.85, y0 + 1.85 - 0.62 * i), STRUT + w, pos="right", gap=0, color=RAW)


@figure("f5-12-summary-databases", size=(FULL, 2.7), kind="drawing",
        alt="Six cards in the order of the work, joined by arrows. 1, a claim: who, when, which unit. 2, the store: is it at home already. 3, the rules: may I ask. 4, one question: a name, a pause, three digits. 5, a test: sum, mass or density. 6, your table: a key, and "
            "nothing lost.")
def summary(c):
    page(c, FULL, 2.7)
    cards = (("1", "a claim", ["Who says it, when,", "and in which unit?"], "Section 1"), ("2", "the store", ["Is the answer at", "home already?"], "Section 3"),
             ("3", "the rules", ["May a program", "ask here?"], "Section 3"), ("4", "one question", ["A name, a pause,", "three digits."], "Section 2"),
             ("5", "a test", ["The sum, the mass,", "the density."], "Sections 1 and 4"), ("6", "your table", ["Join by a key, and", "count the losses."], "Section 5"))
    for k, (n, name, words, where) in enumerate(cards):
        col = k % 3 if k < 3 else 2 - k % 3
        x0, y0 = 0.05 + 4.63 * col, 3.65 if k < 3 else 0.1
        card(c, x0, y0, x0 + 4.1, y0 + 3.0, color=CHOSEN if k == 3 else "muted", width=1.6 if k == 3 else 0.9)
        c.circle((x0 + 0.5, y0 + 2.5), 0.3, color="ink", width=1.0, fill="white")
        c.text((x0 + 0.5, y0 + 2.5), STRUT + n)
        c.text((x0 + 1.0, y0 + 2.5), STRUT + name, pos="right", gap=0, color=CHOSEN)
        lines(c, x0 + 0.3, y0 + 1.75, words, step=0.54)
        c.text((x0 + 0.3, y0 + 0.4), STRUT + where, pos="right", gap=0, size=FINE, color=RAW)
    for p, q in (((4.18, 5.15), (4.65, 5.15)), ((8.81, 5.15), (9.28, 5.15)), ((11.36, 3.62), (11.36, 3.14)), ((9.28, 1.6), (8.81, 1.6)), ((4.65, 1.6), (4.18, 1.6))):
        c.arrow(p, q, color="ink", width=1.5)
