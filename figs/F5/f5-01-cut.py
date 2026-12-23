"""F5, Chapter 1, Section 2: five kinds of characters, the scissors, and the loop that takes one character after the other."""

import math

from _f5_01 import BAD, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, card, code, cross, cut, lines, page, row, strip, tick, tint, tt

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

CAP, SMALL, DIGIT, SIGN = "#1D4ED8", "#0F6868", "#B45309", "#6B7280"


def kind(r):
    return CAP if r.isupper() else SMALL if r.islower() else DIGIT if r.isdigit() else SIGN


def dyed(text):
    return {k: tint(kind(r), 0.78) for k, r in enumerate(text)}


@figure("f5-01-kinds-of-characters", size=(FULL, 1.95), kind="drawing",
        alt="Five baskets for the characters of a formula. Capitals, A to Z, begin a symbol. Small letters, a to z, end one. Digits, 0 to 9, make a count. "
            "The two brackets open and close a group. The dot, or a star for it, begins a new group.")
def kinds(c):
    page(c, FULL, 1.95)
    for k, (name, some, words, colour) in enumerate((("capital", ["C", "O", "N"], ["begins", "a symbol"], CAP), ("small letter", ["a", "u", "l"], ["ends", "a symbol"], SMALL),
                                                     ("digit", ["2", "1", "0"], ["makes", "a count"], DIGIT), ("bracket", ["(", ")"], ["opens, closes", "a group"], SIGN),
                                                     ("dot", ["·", "*"], ["begins the", "next group"], SIGN))):
        x = 1.38 + 2.68 * k
        c.path([(x - 1.12, 3.5), (x - 0.88, 1.75), (x + 0.88, 1.75), (x + 1.12, 3.5)], color=colour, width=1.6, fill=tint(colour, 0.88))
        n = len(some)
        for i, r in enumerate(some):
            a = x + 0.52 * (i - (n - 1) / 2)
            c.polygon([(a - 0.22, 2.2), (a + 0.22, 2.2), (a + 0.22, 2.85), (a - 0.22, 2.85)], fill="white", color="ink", width=0.8)
            c.text((a, 2.52), tt(r))
        c.text((x, 4.1), STRUT + name, color=colour)
        lines(c, x, 1.25, words, pos="center", size=FINE)


@figure("f5-01-cut-the-formula", size=(FULL, 1.9), kind="drawing",
        alt="The nine characters of C12H22O11 in a strip. A pair of scissors stands between the 1 and the 2 of the first number, and there the program does not "
            "cut, because a digit after a digit belongs to the same number. Below lie the six pieces that the program makes: C, 12, H, 22, O, 11.")
def scissors(c):
    page(c, FULL, 1.9)
    text = "C12H22O11"
    w, x0 = 1.05, 2.0
    strip(c, x0, 2.6, text, w=w, h=0.95, fills=dyed(text), places=False)
    a = x0 + 2 * w
    c.segment((a, 2.4), (a, 3.75), color=BAD, width=1.6, dash="dashed")
    for s in (-1, 1):
        c.circle((a + 0.2 * s, 4.45), 0.15, color="ink", width=1.4)
        c.segment((a + 0.13 * s, 4.32), (a - 0.12 * s, 3.8), color="ink", width=1.8)
    lines(c, a + 0.75, 4.32, ["no cut here: a digit after a digit"], color=BAD)
    x = x0
    pieces = cut(text)
    gap = (9 * w - len(text) * 0.75) / (len(pieces) - 1)
    for p in pieces:
        strip(c, x, 0.95, p, w=0.75, h=0.75, fills=dyed(p))
        x += 0.75 * len(p) + gap
    c.arrow((x0 + 4.5 * w, 2.45), (x0 + 4.5 * w, 1.85), color="muted", width=1.4)
    c.text((x0 + 4.5 * w, 0.4), STRUT + "six pieces: a symbol and a number, three times")


@figure("f5-01-co-and-co", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of two texts. Above CO, carbon monoxide: a flask that looks empty, molecules of a carbon and an oxygen atom, and two capitals that give two "
            "pieces. Below Co, cobalt: a piece of grey metal, equal atoms in rows, and a capital with a small letter that give one piece.")
def co(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    for c in (see, do, symbols):
        c.segment((0.3, 4.5), (9.7, 4.5), color="light", width=0.8)
    see.circle((5, 6.75), 1.25, color="ink", width=1.1, fill="#FBFCFD")
    see.polygon([(4.6, 7.85), (5.4, 7.85), (5.4, 8.6), (4.6, 8.6)], color="ink", width=1.1, fill="#FBFCFD")
    see.text((1.9, 6.7), STRUT + "a gas", size=FINE)
    see.text((8.1, 6.7), STRUT + "unseen", size=FINE)
    see.polygon([(3.0, 1.9), (4.1, 3.4), (6.0, 3.6), (7.2, 2.7), (6.6, 1.6), (4.3, 1.3)], color="ink", width=1.0, fill="#A8B0BA")
    see.polygon([(4.1, 3.4), (4.9, 2.6), (6.6, 2.7), (6.0, 3.6)], color="ink", width=0.7, fill="#CBD2DA")
    see.text((5, 0.6), STRUT + "a grey metal", size=FINE)
    for x, y, t in ((2.2, 7.4, 20), (5.3, 6.0, -40), (7.9, 7.6, 75)):
        dx, dy = 0.42 * math.cos(math.radians(t)), 0.42 * math.sin(math.radians(t))
        el.atom(do, (x - dx, y - dy), "C", r=0.6, show="none")
        el.atom(do, (x + dx, y + dy), "O", r=0.56, show="none")
    for i in range(5):
        for j in range(3):
            el.atom(do, (2.2 + 1.3 * i + 0.65 * (j % 2), 1.1 + 1.12 * j), "Co", r=0.64, show="none")
    for y, text, words in ((6.2, "CO", "two pieces"), (1.7, "Co", "one piece")):
        x0 = 1.4
        for i, p in enumerate(cut(text)):
            strip(symbols, x0 + 1.8 * i, y, p, w=1.25, h=1.5, fills=dyed(p))
        symbols.text((7.2, y + 0.75), STRUT + words, size=FINE)
    assert cut("CO") == ["C", "O"] and cut("Co") == ["Co"]


@figure("f5-01-loop-as-a-round", size=(0.9 * FULL, 2.3), kind="drawing",
        alt="A round of four stations with arrows. Is there one more character? If yes: look at it. Then act by its kind. Then go on to the next place, and back to the "
            "question. If no: leave the round, the work is done.")
def round_(c):
    page(c, 0.9 * FULL, 2.3)
    st = {"ask": (3.0, 4.6, ["One more character?"]), "look": (8.9, 4.6, ["Look: which kind?"]), "act": (8.9, 1.6, ["Act by the kind."]),
          "next": (3.0, 1.6, ["Go to the next place."])}
    for name, (x, y, words) in st.items():
        q = name == "ask"
        card(c, x - 1.95, y - 0.55, x + 1.95, y + 0.55, color=CHOSEN if q else "muted", fill=tint(CHOSEN, 0.88) if q else "white", width=1.2)
        lines(c, x, y, words, pos="center")
    c.arrow((5.05, 4.6), (6.85, 4.6), width=1.5, color=GOOD)
    c.text((5.95, 4.95), STRUT + "yes", color=GOOD)
    c.arrow((8.9, 3.95), (8.9, 2.25), width=1.5)
    c.arrow((6.85, 1.6), (5.05, 1.6), width=1.5)
    c.arrow((3.0, 2.25), (3.0, 3.95), width=1.5)
    c.path([(2.0, 3.95), (2.0, 3.1), (1.0, 3.1)], color=LOST, width=1.5, arrow="->")
    c.text((1.55, 3.6), STRUT + "no", color=LOST)
    c.text((1.0, 2.7), STRUT + "done", color=LOST)
    c.text((5.95, 3.1), STRUT + "one round for each character", color=RAW)


@figure("f5-01-number-from-digits", size=(FULL, 1.5), kind="drawing",
        alt="How two characters become the number 22. The number so far is 0. The digit 2 comes: ten times 0 plus 2 is 2. The next digit 2 comes: ten times 2 "
            "plus 2 is 22. The next character is the letter O, which is no digit, and the number is ready.")
def digits(c):
    page(c, FULL, 1.5)
    xs = (0.95, 4.95, 8.95, 12.55)
    for k, (n, x) in enumerate(zip(("0", "2", "22", "22"), xs, strict=True)):
        ready = k == 3
        c.circle((x, 1.35), 0.62, color=GOOD if ready else CHOSEN, width=1.6, fill=tint(GOOD if ready else CHOSEN, 0.88))
        c.text((x, 1.35), STRUT + n, size="large")
    for k, (r, words) in enumerate((("2", r"$10 \times 0 + 2$"), ("2", r"$10 \times 2 + 2$"), ("O", "no digit"))):
        a, b = xs[k] + 0.75, xs[k + 1] - 0.75
        c.arrow((a, 1.35), (b, 1.35), width=1.4)
        m = (a + b) / 2
        strip(c, m - 0.3, 2.35, r, w=0.6, h=0.7, fills=dyed(r))
        c.text((m, 1.75), STRUT + words)
    c.text((xs[0], 0.35), STRUT + "so far", color=RAW)
    c.text((xs[3], 0.35), STRUT + "ready", color=GOOD)


@figure("f5-01-slip-of-one", size=(FULL, 2.1), kind="drawing",
        alt="Two loops that differ by minus 1. The right one runs while i is less than the length: from H2O it makes H, 2 and O, and from C12H22O11 all six pieces. The wrong one stops one "
            "place earlier: from H2O the O is lost, and from C12H22O11 it still makes all six pieces, so the fault does not show.")
def slip(c):
    page(c, FULL, 2.1)
    for x, prog, good in ((0.05, "for i < len(signs) {", True), (6.86, "for i < len(signs)-1 {", False)):
        code(c, x, 5.2, [prog], 6.55, step=0.6, marks=None if good else {(0, 18, 19): BAD})
        for y, text in ((3.0, "H2O"), (1.55, "C12H22O11")):
            row(c, x + 0.1, y + 0.3, text)
            a = x + 1.98
            c.arrow((a - 0.06, y + 0.3), (a + 0.18, y + 0.3), color="muted", width=1.1)
            a += 0.25
            pieces = cut(text)
            for k, p in enumerate(pieces):
                lost = not good and text == "H2O" and k == 2
                if lost:
                    a += 0.12
                strip(c, a, y, p, w=0.39, h=0.6, fills={0: "white", 1: "white"} if lost else dyed(p), inks={0: RAW} if lost else None)
                if lost:
                    cross(c, a + 0.195, y + 0.3, 0.33, LOST)
                    c.text((a + 0.75, y + 0.3), STRUT + "never read", pos="right", gap=0, color=LOST)
                a += 0.39 * len(p) + 0.08
        (tick if good else cross)(c, x + 0.35, 0.65)
        c.text((x + 0.8, 0.65), STRUT + ("right for both" if good else "wrong for one, right for the other"), pos="right", gap=0, color=GOOD if good else BAD)


@figure("f5-01-check-cut", size=(0.8 * FULL, 1.1), kind="drawing",
        alt="Check question. The seven characters of C8H9NO2 in a strip, with their places 1 to 7. Below is a line for the pieces.")
def check(c):
    page(c, 0.8 * FULL, 1.1)
    strip(c, 1.9, 1.35, "C8H9NO2", w=1.0, h=0.95, places=True)
    c.text((1.2, 0.35), STRUT + "Pieces:", pos="right", gap=0)
    c.segment((2.6, 0.25), (9.6, 0.25), color="muted", width=0.8)
