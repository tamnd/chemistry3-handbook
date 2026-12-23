"""F5, Chapter 3, Section 3: the head of a spectrum, the signs of a packed line, its pieces, its size, and a lost character."""

import re

from _f5_03 import (CHOSEN, FINE, GOOD, LONG, LOST, PAPER, RAW, SHORT, STRUT, VALUES, Plot, code, cross, lines, page, pieces, row, strip, text_of, tick,
                    tint, tt, unpack)

from chb.figlib import FILL, FULL, figure

STEPS = [b - a for a, b in zip(VALUES, VALUES[1:], strict=False)]
BROKEN = LONG.replace("K1%", "K%")
AFTER = unpack(BROKEN)
GO = "\n".join(text_of("examples", "F5", "cmd", "03-unpack", "main.go"))
HEAD = re.search(r"const standard = `(.*?)`", GO, re.S).group(1).splitlines()
KIND = {"value": CHOSEN, "step": GOOD, "count": LOST}
assert HEAD[14] == "599.860" + LONG and (AFTER[-1], len(AFTER)) == (109, 53) and (min(STEPS), max(STEPS)) == (-5, 21)
assert [a - b for a, b in zip(VALUES, AFTER, strict=True)] == [0] * 36 + [19] * 17


@figure("f5-03-jcamp-head", size=(FULL, 3.05), kind="drawing",
        alt="Eleven lines from the head of a JCAMP-DX file with a sentence beside some of them: the title and the owner are for the person, XUNITS and YUNITS are the units, FIRSTX 599.860 and LASTX 700.158 say where the "
            "readings begin and end, NPOINTS 53 how many there are, YFACTOR 0.001 by what each y is multiplied, XYDATA that the numbers begin here.")
def jcamp_head(c):
    page(c, FULL, 3.05)
    shown = [HEAD[k] for k in (0, 1, 2, 4, 5, 6, 7, 8, 9, 12, 13)]
    x, w, step, top = 0.1, 8.2, 0.6, 7.6
    code(c, x, top, shown, w, step=step)
    notes = ((0, 0, "for the person", RAW), (1, 2, "what kind of file it is", RAW), (3, 3, "for the person", RAW), (4, 5, "the units of x and y", CHOSEN), (6, 7, "the first x and the last", CHOSEN), (8, 8, "how many readings", CHOSEN), (9, 9, "multiply each y by this", LOST),
             (10, 10, "the numbers begin here", GOOD))
    for first, last, words, colour in notes:
        a, b = top - 0.12 - step * first - 0.08, top - 0.12 - step * (last + 1) + 0.08
        c.segment((x + w + 0.2, a), (x + w + 0.2, b), color=colour, width=2.0)
        c.text((x + w + 0.45, (a + b) / 2), STRUT + words, pos="right", gap=0, color=colour)
    c.text((x + 0.1, 0.3), STRUT + "Three lines of the head are not shown here.", pos="right", gap=0, size=FINE, color=RAW)


@figure("f5-03-packed-line", size=(FULL, 2.45), kind="drawing",
        alt="Three kinds of signs. A value: the at sign for 0, A to I for 1 to 9, a to i for minus 1 to minus 9. A step: the percent sign for 0, J to R for 1 to 9, j to r for minus 1 to minus 9. A count: S to Z for 1 to 8, s for 9. "
            "Below, the line A02K5J2%j1TL cut into the pieces A02, K5, J2, percent, j1, T and L.")
def packed_line(c):
    page(c, FULL, 2.45)
    signs = (("a value", CHOSEN, "@ABCDEFGHI", "abcdefghi"), ("a step", GOOD, "%JKLMNOPQR", "jklmnopqr"), ("how often", LOST, "", ""))
    c.text((2.05, 5.9), STRUT + "digit", pos="left", gap=0, size=FINE, color=RAW)
    for k in range(10):
        c.text((2.55 + 0.52 * k, 5.9), str(k), size=FINE, color=RAW)
    for k in range(1, 10):
        c.text((8.3 + 0.52 * k, 5.9), "$-" + str(k) + "$", size=FINE, color=RAW)
    for j, (name, colour, plus, minus) in enumerate(signs):
        y = 5.2 - 0.85 * j
        c.text((0.15, y), STRUT + name, pos="right", gap=0, color=colour)
        cells = [(2.55 + 0.52 * k, s) for k, s in enumerate(plus)] + [(8.3 + 0.52 * (k + 1), s) for k, s in enumerate(minus)]
        if name == "how often":
            cells = [(2.55 + 0.52 * (k + 1), s) for k, s in enumerate("STUVWXYZs")]
        for x, s in cells:
            c.polygon([(x - 0.26, y - 0.32), (x + 0.26, y - 0.32), (x + 0.26, y + 0.32), (x - 0.26, y + 0.32)], fill=tint(colour, 0.85), color=colour, width=0.9, layer=FILL)
            c.text((x, y), tt(s))
    c.text((8.56, 3.5), STRUT + "the first time counts as well", pos="right", gap=0, size=FINE, color=LOST)
    x = 1.0
    for text, kind, number in pieces(SHORT):
        w = 0.5 * len(text)
        strip(c, x, 1.35, text, w=0.5, h=0.7, fills=dict.fromkeys(range(len(text)), tint(KIND[kind], 0.8)))
        words = str(number) if kind == "value" else f"${number:+d}$" if number else "$0$"
        if kind == "count":
            words = "twice"
        c.text((x + w / 2, 0.95), STRUT + words, size=FINE, color=KIND[kind])
        x += w + 0.72
    c.text((6.73, 0.35), STRUT + "One example. Each piece begins with a sign that is no digit.", size=FINE, color=RAW)


@figure("f5-03-unpack-by-hand", size=(FULL, 2.3), kind="graph",
        alt="The packed line A02K5J2%j1TL in twelve boxes. The first four pieces are read. Below, the readings so far as filled dots: 102, 127, 139 and 139, and three empty places for the rest.")
def unpack_by_hand(c):
    page(c, FULL, 2.3)
    done = 4
    parts = pieces(SHORT)
    w, x0, y = 0.72, 2.4, 4.65
    read = sum(len(p[0]) for p in parts[:done])
    strip(c, x0, y, SHORT, w=w, h=0.8, fills=dict.fromkeys(range(read), tint(CHOSEN, 0.75)))
    at = x0
    for k, (text, _, _) in enumerate(parts):
        c.segment((at, y - 0.18), (at, y + 0.98), color=CHOSEN if k == done else "ink", width=2.6 if k == done else 1.6)
        at += w * len(text)
    values = unpack(SHORT)
    n = len(unpack("".join(p[0] for p in parts[:done])))
    p = Plot(c, (2.4, 0.95, 11.04, 3.9), (0.5, 7.5), (95, 145))
    p.axes(range(1, 8), (100, 120, 140), "number of the reading", "")
    c.text((1.2, 3.95), STRUT + "reading", size=FINE)
    p.line([(k + 1, v) for k, v in enumerate(values[:n])], color=CHOSEN, width=0.9)
    p.dots([(k + 1, v) for k, v in enumerate(values[:n])], r=2.4, color="ink")
    for k, v in enumerate(values[:n]):
        a, b = p.at(k + 1, v)
        c.text((a, b - 0.36) if k > 1 else (a + 0.48, b - 0.1), str(v), size=FINE)
    for k in range(n, 7):
        a, b = p.at(k + 1, 95)
        c.text((a, b + 0.4), "?", color=RAW)
    c.text((11.3, 3.5), STRUT + "step 4: 0", pos="right", gap=0, size=FINE, color=CHOSEN)


@figure("f5-03-differences-are-small", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with one scale. Above, the 53 readings of the spectrum, which go from 0 to 128. Below, the 52 steps between them, all between minus 5 and 21, near the line of zero.")
def differences(c):
    page(c, FULL, 2.7)
    unit = 3.3 / 135
    p = Plot(c, (1.4, 3.0, 9.6, 3.0 + 135 * unit), (0, 54), (0, 135))
    p.axes((), (0, 50, 100), "", "the readings")
    p.dots([(k + 1, v) for k, v in enumerate(VALUES)], r=1.5, color="ink")
    low, high = -10, 30
    q = Plot(c, (1.4, 1.05, 9.6, 1.05 + (high - low) * unit), (0, 54), (low, high))
    q.axes((1, 10, 20, 30, 40, 50), (0, 20), "number of the reading", "the steps, in the same units")
    c.segment(q.at(0, 0), q.at(54, 0), color="muted", width=0.6)
    for k, d in enumerate(STEPS):
        c.segment(q.at(k + 2, 0), q.at(k + 2, d), color=CHOSEN, width=2.2)
    c.text((9.95, 5.6), STRUT + "from 0 to 128", pos="right", gap=0)
    c.text((9.95, 5.12), STRUT + "up to three digits", pos="right", gap=0, size=FINE)
    c.text((9.95, 1.85), STRUT + "$-5$ to 21", pos="right", gap=0, color=CHOSEN)
    c.text((9.95, 1.37), STRUT + "mostly one digit", pos="right", gap=0, size=FINE, color=CHOSEN)


def packed(numbers, sets):
    plus, minus = sets
    return "".join((plus[int(str(abs(n))[0])] if n >= 0 else minus[int(str(-n)[0]) - 1]) + str(abs(n))[1:] for n in numbers)


@figure("f5-03-size-of-four-forms", size=(FULL, 2.3), kind="graph",
        alt="Four bars for the same 53 readings. Plain numbers with a blank between them take 139 characters, letters in place of the blanks 87, steps 56, and steps with a count of what repeats 53.")
def four_forms(c):
    page(c, FULL, 2.3)
    plain = " ".join(map(str, VALUES))
    squeezed = packed(VALUES, ("@ABCDEFGHI", "abcdefghi"))
    stepped = "@" + packed(STEPS, ("%JKLMNOPQR", "jklmnopqr"))
    forms = (("plain numbers", plain), ("1. no blank", squeezed), ("2. steps", stepped), ("3. count what repeats", LONG))
    assert [len(t) for _, t in forms] == [139, 87, 56, 53] and unpack(squeezed) == VALUES == unpack(stepped)
    for k, (name, text) in enumerate(forms):
        y = 5.0 - 1.4 * k
        c.text((0.2, y + 0.38), STRUT + name, pos="right", gap=0)
        u = 0.2 + len(text) * 0.079
        c.polygon([(0.2, y - 0.4), (u, y - 0.4), (u, y + 0.08), (0.2, y + 0.08)], fill=tint(CHOSEN, 0.7) if k == 3 else "#D6DAE0", color=CHOSEN if k == 3 else "muted", width=1.0, layer=FILL)
        c.text((u + 0.15, y - 0.16), STRUT + str(len(text)) + ("" if k else " characters"), pos="right", gap=0, color=CHOSEN if k == 3 else "ink")
        n = min(len(text), 22)
        row(c, 0.3, y - 0.16, text[:n] if k else text[:n].rstrip())


@figure("f5-03-one-lost-character", size=(FULL, 2.35), kind="graph",
        alt="Two graphs of the 53 readings. Left, one character was lost in the packed line: from the 37th reading on all 17 dots lie 19 below the true line and end at 109. Right, one digit was lost in the plain numbers: "
            "a single dot has fallen from 35 to 5, and all others lie on the line.")
def one_lost(c):
    page(c, FULL, 2.35)
    plain = [5 if k == 38 else v for k, v in enumerate(VALUES)]
    assert VALUES[38] == 35 and sum(a != b for a, b in zip(plain, VALUES, strict=True)) == 1
    for x, values, words, more in ((1.1, AFTER, "in the packed line", "17 readings, each 19 too low"), (7.9, plain, "in the plain numbers", "one reading, 5 for 35")):
        p = Plot(c, (x, 1.1, x + 5.3, 4.85), (0, 54), (-4, 135))
        p.axes((1, 20, 40), (0, 50, 100), "number of the reading", "")
        p.line([(k + 1, v) for k, v in enumerate(VALUES)], color=RAW, width=0.9)
        p.dots([(k + 1, v) for k, v in enumerate(values) if v == VALUES[k]], r=1.3, color="ink")
        p.dots([(k + 1, v) for k, v in enumerate(values) if v != VALUES[k]], r=1.8, color=LOST)
        c.text((x + 0.1, 5.55), STRUT + words, pos="right", gap=0)
        c.text((x + 0.25, 5.0), STRUT + more, pos="right", gap=0, size=FINE, color=LOST)
    c.text((1.4, 4.3), STRUT + "line: as it was", pos="right", gap=0, size=FINE, color=RAW)


@figure("f5-03-last-value-checks", size=(FULL, 2.05), kind="drawing",
        alt="Two rows. In the file as it was, the steps end at 128 and the last line, 700.158A28, says 128: a tick. In the file with a lost sign the steps end at 109 and the last line says 128: a cross, and the program says that a sign is wrong or lost.")
def last_value(c):
    page(c, FULL, 2.05)
    c.text((3.0, 4.88), STRUT + "the end of the steps")
    c.text((8.0, 4.88), STRUT + "the last line of the data")
    for y, end, good, words in ((3.2, VALUES[-1], True, ("the file as it was", "They agree.")), (1.1, AFTER[-1], False, ("one sign lost", "A sign is wrong", "or lost."))):
        colour = GOOD if good else LOST
        c.text((0.15, y + 0.95), STRUT + words[0], pos="right", gap=0, size=FINE, color=RAW)
        c.polygon([(0.15, y - 0.42), (3.6, y - 0.42), (3.6, y + 0.42), (0.15, y + 0.42)], fill=PAPER, color="muted", width=0.8, layer=FILL)
        row(c, 0.4, y, "...Q T O J1 P".replace(" ", ""), size="large", pitch=0.29)
        c.arrow((3.75, y), (4.35, y), color="muted", width=1.2)
        c.text((4.8, y), str(end), size="Large", color=colour)
        c.polygon([(6.3, y - 0.42), (9.8, y - 0.42), (9.8, y + 0.42), (6.3, y + 0.42)], fill=PAPER, color="muted", width=0.8, layer=FILL)
        c.polygon([(6.5 + 7 * 0.29, y - 0.3), (6.5 + 10 * 0.29, y - 0.3), (6.5 + 10 * 0.29, y + 0.3), (6.5 + 7 * 0.29, y + 0.3)], fill=tint(CHOSEN, 0.75), color=None, layer=FILL)
        row(c, 6.5, y, HEAD[15], size="large", pitch=0.29)
        c.text((5.75, y), "$=$" if good else "$\\neq$", size="Large", color=colour)
        c.text((8.95, y - 0.72), STRUT + "128", size=FINE, color=CHOSEN)
        (tick if good else cross)(c, 10.3, y)
        lines(c, 10.7, y if good else y + 0.21, words[1:], step=0.42, size=FINE, color=colour)
    assert HEAD[15] == "700.158A28" and LONG.endswith("QTOJ1P") and BROKEN.endswith("QTOJ1P")


@figure("f5-03-check-unpack", size=(FULL, 1.35), kind="drawing",
        alt="The packed line C0J1TkLl in eight boxes, and below it six empty boxes with the numbers 1 to 6 for the readings.")
def check_unpack(c):
    page(c, FULL, 1.35)
    line = "C0J1TkLl"
    assert unpack(line) == [30, 41, 52, 50, 53, 50]
    c.text((3.7, 2.65), STRUT + "packed", pos="left", gap=0)
    strip(c, 4.1, 2.25, line, w=0.8, h=0.8, size="large")
    c.text((3.7, 1.05), STRUT + "readings", pos="left", gap=0)
    for k in range(6):
        a = 4.1 + 1.45 * k
        c.polygon([(a, 0.65), (a + 1.25, 0.65), (a + 1.25, 1.45), (a, 1.45)], fill="white", color="ink", width=0.9)
        c.text((a + 0.62, 0.32), STRUT + str(k + 1), size=FINE, color=RAW)


@figure("f5-03-answer-unpacked", size=(4.8, 2.15), kind="graph",
        alt="The readings of B5K4J1%j3TkN as eight dots: 25, 49, 60, 60, 47, 34, 32 and 37. An arrow leads from each to the next, with its piece beside it: K4, J1, percent, j3, T, k and N.")
def answer(c):
    page(c, 4.8, 2.15)
    line = "B5K4J1%j3TkN"
    values = unpack(line)
    assert values == [25, 49, 60, 60, 47, 34, 32, 37]
    p = Plot(c, (1.1, 1.05, 11.9, 4.75), (0.4, 8.6), (15, 70))
    p.axes(range(1, 9), (20, 40, 60), "number of the reading", "reading")
    at = [p.at(k + 1, v) for k, v in enumerate(values)]
    for (text, kind, _), a, b in zip(pieces(line)[1:], at, at[1:], strict=False):
        c.arrow((a[0] + 0.16, a[1] + 0.16 * (b[1] - a[1]) / (b[0] - a[0])), (b[0] - 0.16, b[1] - 0.16 * (b[1] - a[1]) / (b[0] - a[0])), color=KIND[kind], width=1.4)
        up = b[1] >= a[1]
        c.text(((a[0] + b[0]) / 2 + (-0.32 if up and b[1] > a[1] + 0.5 else 0.3 if not up else 0), (a[1] + b[1]) / 2 + 0.3), tt(text), color=KIND[kind])
    for k, v in enumerate(values):
        c.point(at[k], color="ink", r=2.2)
        c.text((at[k][0] + (0.1 if k in (6, 7, 0) else 0), at[k][1] - 0.36), str(v), size=FINE)
    c.text((at[0][0] - 0.05, at[0][1] + 0.4), tt("B5"), color=CHOSEN)
