"""I3, Chapter 2, Section 3: the count with ions. fig:ctn-cut-one-side, fig:ctn-two-counts, fig:ctn-pair-goes, fig:ctn-assigned, fig:ctn-check-both."""

import math

from _i3 import (
    CARBON,
    DISC,
    EDGE,
    GIFT,
    HYDROGEN,
    METAL,
    SHORE,
    SOFT,
    bold,
    ce,
    gift,
    own,
    page,
    panel,
    say,
)
from _i3_complex import Mol, draw
from _i3_numbers import table

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def ball(c, x, y, word, r=0.42, fill=DISC, hue=EDGE):
    c.circle((x, y), r, fill=fill, color=hue, width=1.1)
    c.label((x, y), rf"\mathrm{{{word}}}", pos="center", gap=0)


@figure("i3-02-cut-to-one-side", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="The bond of a metal and a methyl group, cut in two ways. Above in the middle: one open dot at the metal, one filled dot at the methyl group. Below to "
            "one side: both dots at the methyl group with a minus, and a plus on the metal.")
def one_side(c):
    page(c, FULL, 2.2)
    for y, title, ionic in ((4.1, "in the middle", False), (1.35, "to one side", True)):
        panel(c, 0.1, y - 1.25, 13.36, y + 1.35)
        say(c, 0.35, y + 0.98, bold(title), pos="right")
        ball(c, 1.3, y - 0.05, "M")
        ball(c, 4.0, y - 0.05, "CH_3", 0.5, tint(CARBON, 0.72), CARBON)
        c.segment((1.75, y - 0.05), (3.47, y - 0.05), color="light", width=9)
        own(c, 2.52, y - 0.05, 1)
        gift(c, 2.75, y - 0.05, 1)
        x = 2.0 if ionic else 2.635
        c.segment((x, y - 0.5), (x, y + 0.4), color="ink", width=1.3, dash="dashed")
        c.arrow((4.95, y - 0.05), (5.95, y - 0.05), color="mutedtext", width=1.2)
        ball(c, 7.0, y - 0.05, "M")
        ball(c, 9.3, y - 0.05, "CH_3", 0.5, tint(CARBON, 0.72), CARBON)
        if ionic:
            own(c, 8.35, y - 0.05, 1)
            gift(c, 8.55, y - 0.05, 1)
            c.label((7.42, y + 0.35), "+", pos="center", gap=0)
            c.label((9.8, y + 0.42), "-", pos="center", gap=0)
        else:
            own(c, 7.62, y - 0.05, 1)
            gift(c, 8.55, y - 0.05, 1)
        say(c, 10.12, y + 0.22, "the group: 2" if ionic else "the group: 1", pos="right")
        say(c, 10.12, y - 0.32, "the metal: one less" if ionic else "the metal: all its own", pos="right")


@figure("i3-02-two-counts-one-total", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table with six complexes. For each the electrons of the metal and of the neighbours with neutral pieces and with ions. The two totals in each row "
            "are the same: 18, 18, 18, 16, 16, 18.")
def two(c):
    page(c, FULL, 1.95)
    rows = {r["formula"]: r for r in table("complexes.csv")}
    c.rounded_rect(3.5, 0.08, 7.15, 4.85, 0.08, color=None, fill=tint(METAL, 0.92))
    c.rounded_rect(7.3, 0.08, 11.45, 4.85, 0.08, color=None, fill=tint(GIFT, 0.92))
    say(c, 5.3, 4.58, bold("neutral pieces"))
    say(c, 9.4, 4.58, bold("ions"))
    say(c, 0.2, 4.1, "complex", pos="right", color="mutedtext")
    for x, w in ((4.4, "metal"), (6.05, "the others"), (8.3, "metal"), (10.2, "the others"), (12.45, "total")):
        say(c, x, 4.1, w, color="mutedtext")
    c.segment((0.1, 3.82), (13.36, 3.82), color="ink", width=0.9)
    for k, name in enumerate(("Cr(CO)6", "HMn(CO)5", "Cp2Fe", "IrCl(CO)(PPh3)2", "Cp2ZrCl2", "[ReH9]^2-")):
        y = 3.5 - 0.6 * k
        r = rows[name.replace("^", "")]
        g, n, q = int(r["group"]), int(r["given_as_neutral_pieces"]), int(r["charge"])
        d, i, t = int(r["d_electrons"]), int(r["given_as_ions"]), int(r["total_ionic"])
        assert g + n - q == t == d + i == int(r["total_covalent"])
        say(c, 0.2, y, ce(name), pos="right")
        say(c, 4.4, y, f"${g}$")
        say(c, 6.05, y, f"${n}$" + (f" and ${-q}$" if q else ""))
        say(c, 8.3, y, f"${d}$")
        say(c, 10.2, y, f"${i}$")
        say(c, 12.45, y, bold(str(t)))


@figure("i3-02-where-the-pair-goes", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two rows of dots for one complex. In the first row seven open dots stand in the column of the metal and one filled dot in the column of hydrogen. In "
            "the second row one open dot has moved to the hydrogen.")
def pair(c):
    page(c, FULL, 1.75)
    say(c, 0.15, 4.05, ce("HMn(CO)5"), pos="right")
    for x, w, t in ((3.3, 3.4, "Mn"), (6.85, 1.9, "H"), (8.9, 3.0, "five CO")):
        c.rounded_rect(x, 0.15, x + w, 3.7, 0.1, color=SHORE, width=0.9, fill=SOFT)
        say(c, x + w / 2, 4.05, bold(t))
    say(c, 12.75, 4.05, bold("total"))
    for y, name in ((2.95, "neutral pieces"), (0.95, "ions")):
        say(c, 0.15, y, name, pos="right")
        gift(c, 9.15, y, 10)
        say(c, 12.75, y, "$18$")
    own(c, 3.95, 2.95, 7)
    gift(c, 7.72, 2.95, 1)
    own(c, 3.95, 0.95, 6)
    own(c, 7.6, 0.95, 1)
    gift(c, 7.8, 0.95, 1)
    c.arrow((5.45, 2.72), (7.42, 1.08), color="ink", width=1.3)
    say(c, 5.0, 1.75, "one electron", size="footnotesize")
    say(c, 5.0, 0.42, "6 left", size="footnotesize", color="mutedtext")


@figure("i3-02-oxidation-number-is-assigned", size=(FULL, 2.25), aspect="auto", kind="structure",
        alt="Two cards for the ion of rhenium with nine hydrogen atoms. On the left card a drawing with the distance 167 to 170 pm and the word measured. On the "
            "right card a large 7 and the word assigned.")
def assigned(c):
    page(c, FULL, 2.25)
    panel(c, 0.1, 0.1, 7.9, 5.6, "measured, in a crystal")
    panel(c, 8.2, 0.1, 13.36, 5.6, "assigned, by a rule", fill=SOFT)
    mol = Mol().atom("Re", (0, 0, 0))
    lean = math.radians(45)
    for up in (1, -1):
        for a in (30, 150, 270):
            b = math.radians(a)
            mol.atom("H", (1.68 * math.cos(lean) * math.cos(b), 1.68 * math.cos(lean) * math.sin(b), 1.68 * up * math.sin(lean)), 0)
    for a in (90, 210, 330):
        b = math.radians(a)
        mol.atom("H", (1.68 * math.cos(b), 1.68 * math.sin(b), 0), 0)
    draw(c, (2.7, 2.75), mol, 20, 14, 0.9, letters=("H",), size=0.85)
    for x, s in ((0.75, 1), (4.65, -1)):
        c.path([(x + 0.18 * s, 4.8), (x, 4.8), (x, 0.7), (x + 0.18 * s, 0.7)], color="ink", width=1.1)
    c.label((4.72, 4.75), "2-", pos="right", gap=0)
    say(c, 5.4, 3.4, "rhenium to", pos="right")
    say(c, 5.4, 2.95, "hydrogen:", pos="right")
    say(c, 5.4, 2.4, bold("167 to 170 pm"), pos="right", color=HYDROGEN)
    c.text((10.78, 3.4), r"\Huge 7", gap=0)
    say(c, 10.78, 2.2, "oxidation number")
    say(c, 10.78, 1.45, "every pair is written on")
    say(c, 10.78, 1.0, "the side of hydrogen")


@figure("i3-02-check-both-ways", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="A table with three complexes and empty places for the oxidation number, the d electrons, and the totals of the two ways.")
def both(c):
    page(c, FULL, 1.55)
    heads = ((5.35, "neutral pieces"), (8.0, "oxidation no."), (9.9, "d electrons"), (12.0, "ions"))
    say(c, 0.2, 3.55, "complex", pos="right", color="mutedtext")
    for x, w in heads:
        say(c, x, 3.55, w, color="mutedtext")
    c.segment((0.1, 3.2), (13.36, 3.2), color="ink", width=0.9)
    for k, name in enumerate(("HRh(CO)(PPh3)3", "[Fe(CO)4]^2-", "Cp2Ru")):
        y = 2.65 - 0.95 * k
        say(c, 0.2, y, ce(name), pos="right")
        for x, w in ((5.35, 2.6), (8.0, 1.2), (9.9, 1.2), (12.0, 2.4)):
            c.rounded_rect(x - w / 2, y - 0.34, x + w / 2, y + 0.34, 0.05, color=SHORE, width=0.9, fill="white")
