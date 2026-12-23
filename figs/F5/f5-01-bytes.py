"""F5, Chapter 1, Section 4: the dot of a hydrate, its two bytes, and the number that stands before a group."""

import math

from _f5_01 import BAD, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, card, cross, mass, page, row, strip, tick, tint, tt

from chb.figlib import FULL, figure, table
from chb.figlib import chem as ch
from chb.figlib import elements as el

VITRIOL = "CuSO4·5H2O"
SALT = {"Cu": 1, "S": 1, "O": 4}
WATER = mass({"H": 2, "O": 1})
assert f"{mass(SALT) + 5 * WATER:.3f}" == "249.677" and f"{mass(SALT) + WATER:.3f}" == "177.617"


def water(c, x, y, r=0.5, turn=0.0):
    """A water molecule, 104.5 degrees between its bonds."""
    for s in (-1, 1):
        a = math.radians(turn - 90 + s * 52.25)
        el.atom(c, (x + 1.15 * r * math.cos(a), y + 1.15 * r * math.sin(a)), "H", r=0.62 * r, show="none")
    el.atom(c, (x, y), "O", r=r, show="none")


@figure("f5-01-dot-in-bytes", size=(FULL, 1.95), kind="drawing",
        alt="The ten characters of CuSO4 dot 5H2O in a strip above, and eleven numbers in a strip below: 67, 117, 83, 79, 52, 194, 183, 53, 72, 50, 79. Each letter and each "
            "digit has one number under it. The dot, the sixth character, has two numbers, 194 and 183.")
def dot_bytes(c):
    page(c, FULL, 1.95)
    w, x0 = 1.1, 0.68
    n = [len(r.encode()) for r in VITRIOL]
    assert len(VITRIOL) == 10 and sum(n) == 11 and list(VITRIOL.encode())[5:7] == [194, 183]
    at = 0
    for k, (r, size) in enumerate(zip(VITRIOL, n, strict=True)):
        a, b = x0 + w * at, x0 + w * (at + size)
        wide = size > 1
        c.polygon([(a, 3.0), (b, 3.0), (b, 3.95), (a, 3.95)], fill=tint(LOST, 0.75) if wide else "white", color="ink", width=0.9)
        c.text(((a + b) / 2, 3.47), tt(r), size="large")
        c.text(((a + b) / 2, 4.3), STRUT + str(k + 1), size=FINE, color=RAW)
        for j in range(size):
            u = a + w * j
            c.polygon([(u, 1.2), (u + w, 1.2), (u + w, 2.05), (u, 2.05)], fill=tint(LOST if wide else CHOSEN, 0.88), color="muted", width=0.8)
            c.text((u + w / 2, 1.62), tt(str(list(VITRIOL.encode())[at + j])))
            c.segment(((a + b) / 2, 2.97), (u + w / 2, 2.09), color=LOST if wide else "muted", width=1.2 if wide else 0.7)
        at += size
    c.text((6.73, 4.72), STRUT + "ten characters")
    c.text((6.73, 0.75), STRUT + "eleven bytes")


@figure("f5-01-count-the-water", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of blue vitriol. What you see: a blue crystal with slanting faces. What the particles do: one copper ion, one sulfate ion and five water molecules, "
            "counted 1 to 5. What the symbols say: CuSO4 with 159.602, a dot, and 5 H2O with 90.075, together 249.677 gram per mole.")
def count_water(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    top, front, side = "#5B9BE6", "#1F6FD1", "#1556A8"
    see.polygon([(1.7, 2.4), (6.2, 1.6), (7.0, 5.2), (2.6, 6.2)], fill=front, color="ink", width=1.0)
    see.polygon([(6.2, 1.6), (8.4, 3.0), (9.0, 6.3), (7.0, 5.2)], fill=side, color="ink", width=1.0)
    see.polygon([(2.6, 6.2), (7.0, 5.2), (9.0, 6.3), (4.8, 7.3)], fill=top, color="ink", width=1.0)
    see.text((5, 0.75), STRUT + "a blue crystal", size=FINE)
    el.atom(do, (2.6, 6.7), "Cu", r=0.85, charge=2, size=FINE)
    x, y = 7.0, 6.7
    for a in (45, 135, 225, 315):
        el.atom(do, (x + 0.85 * math.cos(math.radians(a)), y + 0.85 * math.sin(math.radians(a))), "O", r=0.56, show="none")
    el.atom(do, (x, y), "S", r=0.62, show="none")
    do.label((x + 1.45, y + 1.0), "2-", pos="right", gap=0, size=FINE)
    for k in range(5):
        px, py = ((1.4, 3.6), (3.8, 4.1), (6.2, 3.6), (8.5, 4.1), (5.0, 1.9))[k]
        water(do, px, py, 0.62, turn=(20, -25, 10, 35, 0)[k])
        do.text((px + 0.95, py + 0.55), STRUT + str(k + 1), size=FINE, color=CHOSEN)
    do.text((5, 0.55), STRUT + "one unit, spread out", size=FINE)
    symbols.label((5, 7.2), r"\mathrm{CuSO_4 \cdot 5\,H_2O}", pos="center")
    for y, a, b in ((5.4, r"\mathrm{CuSO_4}", "159.602"), (4.2, r"\mathrm{5\,H_2O}", "90.075"), (2.7, "", "249.677")):
        if a:
            symbols.label((0.9, y), a, pos="right", gap=0)
        symbols.label((9.1, y), b, pos="left", gap=0)
    symbols.segment((5.6, 3.45), (9.2, 3.45), color="ink", width=0.9)
    symbols.text((5, 1.3), STRUT + "in g/mol", size=FINE)
    assert f"{mass(SALT):.3f}" == "159.602" and f"{5 * WATER:.3f}" == "90.075"


@figure("f5-01-two-readings-of-the-five", size=(FULL, 2.1), kind="particles",
        alt="Two readings of 5H2O. Right: the 5 counts the whole group, five water molecules with ten hydrogen and five oxygen atoms. Wrong: the 5 counts the hydrogen only, ten hydrogen atoms and one "
            "oxygen atom, and four oxygen atoms are missing.")
def two_fives(c):
    page(c, FULL, 2.1)
    card(c, 0.05, 0.1, 7.6, 5.25, color=GOOD, width=1.2)
    card(c, 7.9, 0.1, 13.41, 5.25, color=BAD, width=1.2)
    tick(c, 0.55, 4.8)
    c.text((0.95, 4.8), STRUT + "5 times the group", pos="right", gap=0, color=GOOD)
    cross(c, 8.4, 4.8)
    c.text((8.8, 4.8), STRUT + "5 times the hydrogen", pos="right", gap=0, color=BAD)
    for k in range(5):
        water(c, 1.05 + 1.38 * k, 3.2 - 0.35 * (k % 2), 0.45)
    for k in range(10):
        el.atom(c, (8.75 + 0.62 * (k % 5), 3.6 - 0.75 * (k // 5)), "H", r=0.27, show="none")
    el.atom(c, (12.45, 3.2), "O", r=0.45, show="none")
    c.label((3.8, 1.55), r"\mathrm{H}\,10 \quad \mathrm{O}\,5", pos="center")
    c.label((10.65, 1.55), r"\mathrm{H}\,10 \quad \mathrm{O}\,1", pos="center")
    c.label((3.8, 0.75), r"\mathrm{CuSO_4 \cdot 5\,H_2O}: 249.677\ \mathrm{g/mol}", pos="center")
    wrong = mass(SALT) + mass({"H": 10, "O": 1})
    c.label((10.65, 0.75), rf"{wrong:.3f}\ \mathrm{{g/mol}}", pos="center")
    assert f"{wrong:.3f}" == "185.681"


@figure("f5-01-many-dots", size=(FULL, 2.45), kind="drawing",
        alt="A table of six signs that look like a dot of a hydrate. The middle dot has number 183 and two bytes, and the program reads it. The star has number 42 and one byte, and the program reads it too. The full stop, 46, one "
            "byte. The bullet, 8226, three bytes. The dot for times, 8901, three bytes. The small x, 120, one byte. The program refuses these four.")
def dots(c):
    w = FULL
    page(c, w, 2.45)
    signs = (("·", "middle dot", True), ("*", "star", True), (".", "full stop", False), ("•", "bullet", False), ("⋅", "dot for times", False), ("x", "small letter x", False))
    t = table.Table(c, [["", name, str(ord(r)), str(len(r.encode())), "yes" if ok else "no"] for r, name, ok in signs],
                    head=["sign", "its name", "its number", "bytes", "read here?"], widths=[1.6, 3.6, 2.6, 2.0, 2.6], height=0.76, at=(0.5, 5.75))
    for k, (r, _, ok) in enumerate(signs):
        t.tint(row=k, color="#0F6868" if ok else "#BE123C", k=0.9)
        x, y = 1.3, t.y(k)
        if r in "·•⋅.":
            c.circle((x, y - (0.14 if r == "." else 0)), {"·": 0.05, "•": 0.12, "⋅": 0.055, ".": 0.055}[r], fill="ink", width=0.4)
        else:
            c.text((x, y), tt(r))


@figure("f5-01-check-bytes", size=(0.8 * FULL, 1.55), kind="drawing",
        alt="Check question. Four lines of text, A to D. A: H2O. B: Na2SO4 dot 10H2O. C: 5, space, degree sign, C. D: the micro sign and g.")
def check(c):
    page(c, 0.8 * FULL, 1.55)
    for k, words in enumerate(("H2O", "Na2SO4·10H2O", "5 °C", "µg")):
        x, y = (0.5, 6.0)[k % 2], 2.95 - 1.7 * (k // 2)
        c.text((x, y), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        card(c, x + 0.4, y - 0.45, x + 4.3, y + 0.45, fill="#F6F4EE", r=0.05)
        row(c, x + 0.7, y, words)
