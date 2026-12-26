"""F5, Chapter 13, Section 3: a number for a file. All checksums are computed here, with the library of Python."""

import hashlib
import os

from _f5_13 import BAD, CHOSEN, FULL, GOOD, LOST, PAPER, RAW, ROOT, arrow, card, cross, figure, mid, page, row, say, sheet, tick, tint, tt

from chb.figlib import FILL

with open(os.path.join(ROOT, "data", "P4", "frere-enzyme", "extract", "readings.csv"), "rb") as _f:
    READINGS = _f.read()
OLD, NEW = b"403,48.0,0.2387\n", b"403,48.0,0.2388\n"
assert READINGS.count(OLD) == 1 and len(READINGS) == 6496
with open(os.path.join(ROOT, "examples", "F5", "data", "13-made.txt"), encoding="utf-8") as _f:
    MADE = [line.split() for line in _f if not line.startswith("#")]
assert len(MADE) == 5


def sha(body):
    return hashlib.sha256(body).hexdigest()


def signs(c, x, y, text, other, pitch=0.2):
    """The 64 signs in a row, with a tint behind each sign that is the same in the other row. Gives how many are the same."""
    same = [k for k in range(64) if text[k] == other[k]]
    for k in same:
        c.polygon([(x + k * pitch, y - 0.27), (x + (k + 1) * pitch, y - 0.27), (x + (k + 1) * pitch, y + 0.27), (x + k * pitch, y + 0.27)], fill=tint(LOST, 0.55), color=LOST,
                  width=0.8, layer=FILL)
    row(c, x, y, text, pitch=pitch)
    return len(same)


@figure("f5-13-one-character-all-signs", size=(FULL, 2.0), kind="drawing",
        alt="Two short texts, H 2 with the letter O and H 2 with a zero, each with an arrow to its 64 signs. The first row begins with 04efabdc and the second with fecf1550. Only the few signs that are equal at the same place have a coloured box.")
def one(c):
    page(c, FULL, 2.0)
    a, b = sha(b"H2O"), sha(b"H20")
    assert (a[:8], b[:8]) == ("04efabdc", "fecf1550")
    for y, text, words, code_ in ((4.35, "H2O", "with the letter O", a), (2.0, "H20", "with a zero", b)):
        card(c, 0.3, y - 0.35, 2.0, y + 0.4, fill=PAPER)
        mid(c, 1.15, y, tt(text), size="Large")
        say(c, 2.3, y, words, color=RAW)
        arrow(c, (6.6, y), (8.1, y), color=CHOSEN)
        say(c, 8.3, y, "64 signs", color=CHOSEN)
        n = signs(c, 0.33, y - 0.85, code_, b if code_ is a else a)
    say(c, 0.33, 0.4, f"The {n} marked signs are the same at the same place, by chance.", 13, color=LOST)


@figure("f5-13-change-a-letter", size=(FULL, 2.35), kind="drawing",
        alt="The line 403,48.0,0.2387 of the readings, and below it the same line with 0.2388. The last digit has a box. Under each line stand the 64 signs of the whole file. The first row begins with 681c1c51 and the second with 16d54e10. Three signs are "
            "marked, because they are the same in both rows.")
def change(c):
    page(c, FULL, 2.35)
    a, b = sha(READINGS), sha(READINGS.replace(OLD, NEW))
    assert (a[:8], b[:8]) == ("681c1c51", "16d54e10")
    for y, line, words, code_, other in ((5.2, OLD, "as it was measured", a, b), (2.75, NEW, "one digit is another one", b, a)):
        text = line.decode().strip()
        card(c, 0.3, y - 0.33, 3.7, y + 0.37, fill=PAPER)
        c.polygon([(0.5 + 14 * 0.2, y - 0.24), (0.5 + 15 * 0.2, y - 0.24), (0.5 + 15 * 0.2, y + 0.26), (0.5 + 14 * 0.2, y + 0.26)], fill=tint(CHOSEN, 0.7), color=CHOSEN, width=1.0)
        row(c, 0.5, y, text, pitch=0.2)
        say(c, 3.95, y, "line 179: " + words, 7, color=RAW)
        n = signs(c, 0.33, y - 0.95, code_, other)
    assert n == 3
    say(c, 0.33, 0.95, f"{64 - n} of the 64 signs are others. The {n} marked ones are the same by chance.", 13, color=LOST)
    say(c, 0.33, 0.4, "The file has 6496 characters, and one of them was changed.", 13, color=RAW)


@figure("f5-13-list-of-checksums", size=(FULL, 2.0), kind="drawing",
        alt="On the left a sheet with five lines, each with eight signs and the name of a file: rates.csv 9702200f, rate.svg b141a5d7, straight.svg 98f9e113, whole.svg 41372758 and table.txt 80ad16f9. On the right the five files with a broken edge. An arrow "
            "leads from each line to its file, with a tick.")
def listing(c):
    page(c, FULL, 2.0)
    order = ("rates.csv", "rate.svg", "straight.svg", "whole.svg", "table.txt")
    sums = {name: s for s, name in MADE}
    assert set(order) == set(sums)
    card(c, 0.1, 0.15, 6.7, 4.95, fill=PAPER, color=CHOSEN)
    mid(c, 3.4, 4.55, "the list", color=CHOSEN)
    mid(c, 10.9, 4.55, "the folder " + tt("made"))
    for k, name in enumerate(order):
        y = 3.8 - 0.8 * k
        say(c, 0.4, y, tt(sums[name][:8]) + " ...")
        say(c, 3.3, y, tt(name))
        arrow(c, (6.85, y), (8.55, y), color="muted", width=1.0)
        tick(c, 7.65, y + 0.22, r=0.15)
        sheet(c, 8.85, y - 0.32, w=0.48, h=0.64, kind="made", rows=2)
        say(c, 9.7, y, tt(name))
    c.segment((3.05, 0.3), (3.05, 4.15), color="muted", width=0.7)


@figure("f5-13-what-must-be-fixed", size=(FULL, 2.35), kind="drawing",
        alt="Six cards. Data: a checksum holds them. Program: the history holds it. Versions: they are written into a file. Seed: 1921. Order: sort the files. Digits: print the ones that mean something, 180.156. In the middle below them a table that is the same "
            "letter by letter.")
def fixed(c):
    page(c, FULL, 2.35)
    cards = (("1 the data", "a checksum", "681c1c51"), ("2 the program", "a step of the history", "c13dbff"), ("3 the versions", "a list in the folder", "go 1.26"),
             ("4 the seed", "a number in the command", "1921"), ("5 the order", "sorted names", "a, b, c"), ("6 the digits", "what means something", "180.156"))
    for k, (head, words, sign) in enumerate(cards):
        x, y = 0.05 + 4.5 * (k % 3), 3.95 - 2.05 * (k // 3)
        card(c, x, y, x + 4.35, y + 1.85, color=CHOSEN if k % 2 == 0 else RAW, fill="#FBFCFD")
        say(c, x + 0.2, y + 1.45, head, 4)
        say(c, x + 0.2, y + 0.9, words, 4.15, color=RAW)
        say(c, x + 0.2, y + 0.36, tt(sign), color=CHOSEN)
    arrow(c, (6.73, 1.8), (6.73, 1.2), color=GOOD, width=1.8)
    mid(c, 6.73, 0.75, "the same file, letter by letter", 13, color=GOOD)


@figure("f5-13-last-digit-differs", size=(FULL, 2.45), kind="drawing",
        alt="Two ways to add the mass of glucose. The first adds element by element and the second goes along the molecule. With all digits they print 180.15599999999992 and 180.156, and the checksums 601cdc5e and 88be75c8 are different. With three digits "
            "both print 180.156 and both have the checksum 88be75c8.")
def digits(c):
    page(c, FULL, 2.45)
    w = {"C": 12.011, "H": 1.008, "O": 15.999}
    first = second = 0.0
    for s, n in (("C", 6), ("H", 12), ("O", 6)):
        for _ in range(n):
            first += w[s]
    for _ in range(6):
        for s in "CHHO":
            second += w[s]
    a, b = repr(first), repr(second)
    got = {t: next(h for h in (sha(t.encode()), sha((t + "\n").encode())) if h[:8] in ("601cdc5e", "88be75c8"))[:8] for t in (a, b, f"{first:.3f}", f"{second:.3f}")}
    assert {a, b} == {"180.15599999999992", "180.156"} and f"{first:.3f}" == f"{second:.3f}" == "180.156", (a, b, got)
    card(c, 2.95, 1.05, 8.55, 6.15, color=BAD, fill=tint(BAD, 0.95))
    card(c, 8.95, 1.05, 13.4, 6.15, color=GOOD, fill=tint(GOOD, 0.95))
    mid(c, 5.75, 5.75, "all digits", color=BAD)
    mid(c, 11.17, 5.75, "three digits", color=GOOD)
    for y, order, more, value in ((4.35, "C, then H, then O", "6, 12 and 6", a), (2.35, "C H H O, six times", "atom after atom", b)):
        say(c, 0.05, y + 0.25, order, 2.85)
        say(c, 0.05, y - 0.25, more, 2.85, color=RAW)
        say(c, 3.2, y + 0.3, tt(value))
        say(c, 3.2, y - 0.32, tt(got[value]), color=CHOSEN)
        say(c, 9.2, y + 0.3, tt("180.156"))
        say(c, 9.2, y - 0.32, tt(got["180.156"]), color=CHOSEN)
    mid(c, 5.75, 1.45, "two files", color=BAD)
    mid(c, 11.17, 1.45, "one file", color=GOOD)
    cross(c, 7.9, 3.35, r=0.2)
    tick(c, 12.7, 3.35, r=0.22)
    say(c, 0.05, 0.5, "The second line of each box is the beginning of the checksum.", 13, color=RAW)


@figure("f5-13-check-same-file", size=(FULL, 2.2), kind="drawing",
        alt="Four pairs of files. A: run3.csv and copy.csv, all 64 signs are the same. B: run3.csv twice, both with 6 kilobytes, the signs begin with 7c21e0fa and e90b14d3. C: two files, only the first two signs are known, 7c and 7c. D: the signs begin with "
            "7c21e0fa and 7c21e0f8.")
def check(c):
    page(c, FULL, 2.2)
    pairs = (("A", "run3.csv", "copy.csv", "7c21e0fa ...", "7c21e0fa ...", "all 64 signs are the same"), ("B", "run3.csv", "run3.csv", "7c21e0fa ...", "e90b14d3 ...", "both have 6 kB"),
             ("C", "run3.csv", "run7.csv", "7c", "7c", "only two signs are known"), ("D", "run3.csv", "run3.csv", "7c21e0fa ...", "7c21e0f8 ...", "seven of eight are the same"))
    for k, (name, f1, f2, s1, s2, words) in enumerate(pairs):
        x, y = 0.05 + 6.8 * (k % 2), 2.95 - 2.8 * (k // 2)
        card(c, x, y, x + 6.55, y + 2.55, fill="#FBFCFD")
        say(c, x + 0.2, y + 2.15, r"\textbf{" + name + "}")
        for j, (f, s) in enumerate(((f1, s1), (f2, s2))):
            yy = y + 1.65 - 0.62 * j
            sheet(c, x + 0.75, yy - 0.26, w=0.4, h=0.53, rows=2)
            say(c, x + 1.45, yy, tt(f))
            say(c, x + 3.6, yy, tt(s), color=CHOSEN)
        say(c, x + 0.75, y + 0.4, words, 5.6, color=RAW)
