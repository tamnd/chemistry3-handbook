"""F5, Chapter 3, Section 2: where a field ends, comma or point, a reader that stops, a guess in silence, a gap, and columns."""

from _f5_03 import (BAD, CHOSEN, FINE, GOOD, LOST, PITCH, RAW, STRUT, Plot, card, code, cross, lines, page, row, strip, text_of, tick, tint, tt)

from chb.figlib import FILL, FULL, figure

CUP = text_of("examples", "F5", "data", "03-ten-lines.csv")
GAP = text_of("examples", "F5", "data", "03-gap.csv")


@figure("f5-03-one-line-many-readings", size=(FULL, 2.15), kind="drawing",
        alt="The line 0,5 1,25 three times, as eight boxes. Cut at the blank, with a comma as decimal sign, it gives the two numbers 0.5 and 1.25. Cut at the comma it gives 0, then 5 blank 1, which is no number, "
            "and 25. Cut at the comma and at the blank it gives the four numbers 0, 5, 1 and 25.")
def many_readings(c):
    page(c, FULL, 2.15)
    text, w, x = "0,5 1,25", 0.56, 4.1
    ways = (("at the blank", (3,), "0.5 and 1.25", "two numbers", CHOSEN), ("at the comma", (1, 5), "0 and 5 1 and 25", "5 1 is no number", LOST),
            ("at both", (1, 3, 5), "0 and 5 and 1 and 25", "four numbers", LOST))
    for k, (how, cuts, gives, words, colour) in enumerate(ways):
        y = 4.05 - 1.75 * k
        c.text((0.15, y + 0.33), STRUT + "cut " + how, pos="right", gap=0)
        strip(c, x, y, text, w=w, h=0.66, fills={j: tint(colour, 0.7) for j in cuts})
        for j in cuts:
            c.segment((x + (j + 0.5) * w, y - 0.22), (x + (j + 0.5) * w, y - 0.02), color=colour, width=1.6)
            c.segment((x + (j + 0.5) * w, y + 0.68), (x + (j + 0.5) * w, y + 0.88), color=colour, width=1.6)
        c.arrow((x + 8 * w + 0.15, y + 0.33), (x + 8 * w + 0.75, y + 0.33), color="muted", width=1.2)
        c.text((x + 8 * w + 0.9, y + 0.55), STRUT + gives, pos="right", gap=0)
        c.text((x + 8 * w + 0.9, y + 0.08), STRUT + words, pos="right", gap=0, size=FINE, color=colour)
    c.text((0.15, 4.05 - 0.12), STRUT + "the comma is decimal", pos="right", gap=0, size=FINE, color=RAW)


@figure("f5-03-comma-or-point", size=(FULL, 2.05), kind="drawing",
        alt="Two rows. A person writes 3,14 with a decimal comma, and a program that expects a point may stop, may read two fields, 3 and 14, or may leave the comma out and read 314. "
            "A person writes 3.14 with a decimal point, and a program that expects a comma may stop, or may leave the point out and read 314.")
def comma_or_point(c):
    page(c, FULL, 2.05)
    c.text((1.6, 4.85), STRUT + "a person writes")
    c.text((5.4, 4.85), STRUT + "the program expects")
    c.text((10.6, 4.85), STRUT + "what it may do")
    for y, wrote, wants, may in ((3.5, "3,14", "3.14", ("It stops and asks.", "It reads two fields: 3 and 14.", "It drops the comma: 314.")),
                                 (1.25, "3.14", "3,14", ("It stops and asks.", "It drops the point: 314.", ""))):
        card(c, 0.4, y - 0.55, 2.8, y + 0.55, color=CHOSEN, width=1.4)
        c.text((1.6, y), tt(wrote), size="Large")
        c.arrow((3.0, y), (4.0, y), color="muted", width=1.5)
        card(c, 4.2, y - 0.55, 6.6, y + 0.55)
        c.text((5.4, y), tt(wants), size="Large", color=RAW)
        c.arrow((6.8, y), (7.6, y), color="muted", width=1.5)
        for k, words in enumerate(w for w in may if w):
            v = y + 0.5 * (len([w for w in may if w]) - 1) / 1 * 0.6 - 0.6 * k
            (tick if k == 0 else cross)(c, 8.05, v, r=0.13)
            c.text((8.4, v), STRUT + words, pos="right", gap=0)


@figure("f5-03-reader-stops", size=(FULL, 2.3), kind="drawing",
        alt="Five lines of a file go through two questions: as many fields as names, and each field a number or empty. Lines 6 and 7 get a tick for both. Line 8 has 5;42,9, gets a tick and then a cross, and the reading ends with the message: "
            "line 8, column 2: found 42,9, and a number was expected; is this a decimal comma? Lines 9 and 10 are not read.")
def reader_stops(c):
    page(c, FULL, 2.3)
    lines(c, 4.55, 5.5, ["As many fields", "as there are names?"], step=0.42, size=FINE)
    lines(c, 8.6, 5.5, ["Each field a number,", "or empty?"], step=0.42, size=FINE)
    assert CUP[7] == "5;42,9"
    for k in range(5):
        y, n = 4.3 - 0.6 * k, 6 + k
        after = n > 8
        c.text((0.5, y), str(n), size=FINE, color=RAW)
        if n == 8:
            c.polygon([(0.9, y - 0.27), (3.3, y - 0.27), (3.3, y + 0.27), (0.9, y + 0.27)], fill=tint(BAD, 0.85), color=None, layer=FILL)
        row(c, 1.2, y, CUP[n - 1], color="muted" if after else "ink")
        if after:
            c.text((5.9, y), STRUT + "not read", size=FINE, color=RAW)
            continue
        c.arrow((3.5, y), (5.5, y), color="muted", width=1.0)
        tick(c, 5.9, y)
        c.arrow((6.4, y), (9.3, y), color="muted", width=1.0)
        (cross if n == 8 else tick)(c, 9.7, y)
        if n != 8:
            c.arrow((10.2, y), (11.2, y), color="muted", width=1.0)
            c.text((11.35, y), STRUT + "into the table", pos="right", gap=0, size=FINE)
    y = 4.3 - 0.6 * 2
    c.path([(9.7, y - 0.3), (9.7, 1.25)], color=BAD, width=1.6, arrow="->")
    card(c, 0.3, 0.1, 13.2, 1.15, color=BAD, fill=tint(BAD, 0.93), width=1.2)
    row(c, 0.6, 0.87, 'line 8, column 2: found "42,9", and a number was expected;')
    row(c, 0.6, 0.38, "is this a decimal comma?")


@figure("f5-03-date-from-a-name", size=(FULL, 1.75), kind="drawing",
        alt="Three names of genes and what a program for tables kept. SEPT2 became 2 September, MARCH1 became 1 March, and TP53 stayed TP53.")
def date_from_name(c):
    page(c, FULL, 1.75)
    c.text((2.3, 4.05), STRUT + "what was typed")
    c.text((8.0, 4.05), STRUT + "what the program kept")
    for y, a, b, bad in ((3.2, "SEPT2", "2 September", True), (2.0, "MARCH1", "1 March", True), (0.8, "TP53", "TP53", False)):
        colour = LOST if bad else GOOD
        card(c, 0.8, y - 0.42, 3.8, y + 0.42)
        c.text((2.3, y), tt(a))
        c.arrow((4.05, y), (6.0, y), color=colour, width=1.7)
        card(c, 6.2, y - 0.42, 9.8, y + 0.42, color=colour, fill=tint(colour, 0.88) if bad else "white", width=1.3)
        c.text((8.0, y), STRUT + b if bad else tt(b))
        (cross if bad else tick)(c, 10.4, y)
        c.text((10.85, y), STRUT + ("the name is gone" if bad else "still a name"), pos="right", gap=0, size=FINE)


@figure("f5-03-empty-is-not-zero", size=(FULL, 2.2), kind="graph",
        alt="A graph with invented readings for five solutions: 0.42, 0.48, nothing at number 3, 0.52 and 0.58, as open rings. A solid blue line at 0.50 is the mean of the four readings. A dashed orange line at 0.40, below all of them, is the mean with a zero in the gap.")
def empty(c):
    page(c, FULL, 2.2)
    p = Plot(c, (1.4, 1.15, 9.6, 4.95), (0.4, 5.6), (0, 0.7))
    p.axes((1, 2, 3, 4, 5), (0, 0.2, 0.4, 0.6), "number of the solution", "absorbance (invented)", fy=lambda y: f"{y:.1f}")
    p.line([(0.4, 0.5), (5.6, 0.5)], color=CHOSEN, width=1.6)
    p.line([(0.4, 0.4), (5.6, 0.4)], color=LOST, width=1.6, dash="dashed")
    values = [(1, 0.42), (2, 0.48), (4, 0.52), (5, 0.58)]
    assert round(sum(v for _, v in values) / 4, 9) == 0.5 and round(sum(v for _, v in values) / 5, 9) == 0.4
    p.dots(values, r=2.6, color="ink", hollow=True)
    x, y = p.at(3, 0)
    c.polygon([(x - 0.5, y + 0.06), (x + 0.5, y + 0.06), (x + 0.5, y + 2.0), (x - 0.5, y + 2.0)], fill="#F1F3F5", color="muted", width=0.8, dash="dashed", layer=FILL)
    c.text((x, y + 1.2), "?", size="Large", color=RAW)
    c.text((x, y + 0.4), STRUT + "a gap", size=FINE)
    y1, y2 = p.at(0, 0.5)[1], p.at(0, 0.4)[1]
    c.text((9.85, y1 + 0.24), STRUT + "2.00 / 4 = 0.50", pos="right", gap=0, color=CHOSEN)
    c.text((9.85, y1 - 0.14), STRUT + "without the gap", pos="right", gap=0, size=FINE, color=CHOSEN)
    c.text((9.85, y2 - 0.16), STRUT + "2.00 / 5 = 0.40", pos="right", gap=0, color=LOST)
    c.text((9.85, y2 - 0.6), STRUT + "with a zero in the gap", pos="right", gap=0, size=FINE, color=LOST)


@figure("f5-03-columns-in-memory", size=(FULL, 2.05), kind="drawing",
        alt="Left, a file with the names number and absorbance and five rows, the third with nothing behind the semicolon. An arrow leads to two columns on the right. The column number has 1, 2, 3, 4, 5. "
            "The column absorbance has 0.42, 0.48, NaN, 0.52, 0.58, so the gap keeps its place.")
def columns(c):
    page(c, FULL, 2.05)
    c.text((2.0, 4.85), STRUT + "in the file: rows")
    code(c, 0.3, 4.55, GAP[1:], 3.65, step=0.6, marks={(3, 0, 1): LOST})
    c.arrow((4.3, 2.6), (5.8, 2.6), color=CHOSEN, width=2.0)
    c.text((5.05, 3.0), STRUT + "turned", size=FINE, color=CHOSEN)
    c.text((8.7, 4.85), STRUT + "in the program: columns")
    cells = [line.split(";") for line in GAP[2:]]
    for x, name, values in ((6.3, "number", [a for a, _ in cells]), (9.0, "absorbance", [b or "NaN" for _, b in cells])):
        card(c, x, 3.75, x + 2.3, 4.45, color=CHOSEN, fill=tint(CHOSEN, 0.85), width=1.3)
        c.text((x + 1.15, 4.1), tt(name))
        for k, value in enumerate(values):
            y = 3.65 - 0.68 * k
            gap = value == "NaN"
            c.polygon([(x, y - 0.62), (x + 2.3, y - 0.62), (x + 2.3, y), (x, y)], fill=tint(LOST, 0.75) if gap else "white", color="ink", width=0.8, layer=FILL)
            c.text((x + 1.15, y - 0.31), tt(value))
    c.text((11.45, 3.65 - 0.68 * 2 - 0.31), STRUT + "a gap, in place 3", pos="right", gap=0, size=FINE, color=LOST)
    assert [b for _, b in cells] == ["0.42", "0.48", "", "0.52", "0.58"]


@figure("f5-03-check-separator", size=(FULL, 1.35), kind="drawing",
        alt="Four pieces of files. A: time;pH, then 0,0;7,1, then 0,5;7,3. B: time,pH, then 0.0,7.1, then 0.5,7.3. C, with tabs drawn as arrows: time, T, pH, then 0.0, 21.4, 7.1, then 0.5, two tabs, 7.3. "
            "D, with blanks drawn as dots: time, T, pH, then 0.0, 21.4, 7.1, then 0.5, two blanks, 7.3.")
def check_separator(c):
    page(c, FULL, 1.35)
    sheets = (("A", ["time;pH", "0,0;7,1", "0,5;7,3"]), ("B", ["time,pH", "0.0,7.1", "0.5,7.3"]), ("C", ["time\tT\tpH", "0.0\t21.4\t7.1", "0.5\t\t7.3"]),
              ("D", ["time T pH", "0.0 21.4 7.1", "0.5  7.3"]))
    x = 0.1
    for name, rows in sheets:
        w = 2.55 if name in "AB" else 3.7
        c.text((x + w / 2, 3.15), STRUT + name)
        code(c, x, 2.85, [r.replace("\t", "  ") for r in rows] if name == "C" else rows, w, step=0.72)
        for k, words in enumerate(rows):
            y, col = 2.85 - 0.12 - 0.72 * (k + 0.5), 0
            for sign in words:
                a = x + 0.18 + col * PITCH
                if sign == "\t":
                    c.arrow((a + 0.03, y), (a + 2 * PITCH - 0.03, y), color=CHOSEN, width=1.0)
                    col += 1
                elif sign == " ":
                    c.circle((a + PITCH / 2, y), 0.035, n=16, fill=CHOSEN, color=None)
                col += 1
        x += w + 0.25
