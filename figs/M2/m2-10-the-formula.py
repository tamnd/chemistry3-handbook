"""M2 Chapter 10, opening and Section 10.1: a stone and its label, three views of wuestite, the ranges of six oxides, two centuries of an argument, and a table."""

from _m2_10 import *
from chb.figlib import WIDE


@figure("m2-10-opening-label-in-a-museum", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A black stone in a museum with the label: wüstite, FeO. Beside it stands a card with three lines: the formula FeO asks for 77.7 percent iron by mass, the richest of six samples had 76.7 percent, who is wrong?")
def label(c):
    page(c, FULL, 2.2)
    c.segment((0.4, 0.75), (13.1, 0.75), color=EDGE, width=1.4)
    stone = [(1.1, 0.8), (0.75, 1.9), (1.5, 3.1), (2.6, 3.9), (3.9, 3.7), (4.9, 2.7), (5.2, 1.5), (4.7, 0.8)]
    c.polygon(stone, fill="#30343B", color="#111827", width=1.4)
    for tri, ink in (([(1.5, 3.1), (2.6, 3.9), (3.0, 2.6)], "#5B626D"), ([(2.6, 3.9), (3.9, 3.7), (3.0, 2.6)], "#777F8B"), ([(3.9, 3.7), (4.9, 2.7), (3.0, 2.6)], "#4B515B"),
                     ([(3.0, 2.6), (4.9, 2.7), (5.2, 1.5), (3.6, 1.3)], "#3C4149"), ([(0.75, 1.9), (1.5, 3.1), (3.0, 2.6), (2.0, 1.5)], "#454B54")):
        c.polygon(tri, fill=ink, color="#111827", width=0.7)
    card(c, 7.0, 1.55, 2.6, 1.3, ("wüstite", "FeO"), AMBER)
    for k, (a, b) in enumerate((("FeO asks for", "77.7\\% iron"), ("the richest sample had", "76.7\\% iron"))):
        words(c, 11.35, 4.7 - 0.6 * k, a, "left", INK2)
        words(c, 11.5, 4.7 - 0.6 * k, b, "right")
    words(c, 11.35, 3.35, "Who is wrong?", "center", ROSE, size="large")


@figure("m2-10-three-views-wustite", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a black grain. For the ions: a layer of iron and oxide ions in which two places for iron are empty and four ions of iron carry three charges. On paper: the formula Fe with the index one minus x, and O, with x near 0.05 or more.")
def views(c):
    page(c, FULL, 2.3)
    for x, t in ((1.9, "for the eye"), (6.7, "for the ions"), (11.5, "on paper")):
        words(c, x, 5.45, t, colour="mutedtext")
    for x in (3.7, 9.75):
        c.segment((x, 0.5), (x, 5.5), color=PALE, width=0.8)
    c.polygon([(0.9, 2.0), (1.1, 3.4), (2.1, 4.0), (2.9, 3.2), (2.8, 1.9), (1.8, 1.5)], fill="#30343B", color="#111827", width=1.4)
    c.polygon([(1.1, 3.4), (2.1, 4.0), (2.0, 2.9)], fill="#6B7280", color="#111827", width=0.6)
    c.polygon([(2.1, 4.0), (2.9, 3.2), (2.0, 2.9)], fill="#4B5563", color="#111827", width=0.6)
    s = 0.74
    iron_layer(c, 6.72 - 3 * s, 1.35, 7, 5, s, ((2, 2), (5, 1)), ((1, 3), (4, 2), (3, 1), (5, 3)))
    c.text((11.5, 3.5), r"$\mathrm{Fe}_{1-x}\mathrm{O}$", size="Huge")
    words(c, 11.5, 2.3, "one letter for the")
    words(c, 11.5, 1.84, "share of empty places")
    note(c, 13.35, 0.2, "ideal layer")


RANGES = (("nickel oxide", "NiO", 1.0, 1.01), ("manganese oxide", "MnO", 1.0, 1.11), ("iron oxide", "FeO", 1.04, 1.18),
          ("vanadium oxide", "VO", 0.8, 1.3), ("titanium oxide", "TiO", 0.8, 1.3), ("cerium oxide", r"CeO$_2$", 1.72, 2.0))


@figure("m2-10-range-of-one-phase", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Six oxides as bars on a line that gives the oxygen atoms for one metal atom. Nickel oxide is a thin line at 1. Manganese oxide goes from 1 to 1.11. Iron oxide goes from 1.04 to 1.18 and does not reach 1. Vanadium and titanium oxide go from 0.8 to 1.3. Cerium oxide goes from 1.72 to 2.")
def ranges(c):
    page(c, FULL, 2.75)
    at = plot(c, 4.3, 1.25, 8.6, 5.1, (0.7, 2.1), (0, 6), [0.8, 1, 1.2, 1.4, 1.6, 1.8, 2], [], "oxygen atoms for one metal atom")
    for x in (1, 2):
        c.segment(at(x, 0), at(x, 6), color=GREY, width=0.9, dash="dashed")
    for k, (name, f, a, b) in enumerate(RANGES):
        y = 5.5 - k
        words(c, 4.1, at(1, y)[1], f"{name}, {f}", "left", gap=1)
        p, q = at(a, y - 0.28), at(b, y + 0.28)
        ink = ROSE if f == "FeO" else TEAL
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(ink, 0.6), color=ink, width=1.1)


@figure("m2-10-proust-and-berthollet", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A line of time with seven events. 1799: Proust, fixed proportions. After 1800: Berthollet says any proportion can be. 1805: Dalton, whole atoms. Around 1912: Kurnakov names daltonides and berthollides. 1921: Vegard, the edge follows the mixture. 1933: Jette and Foote weigh and measure wüstite. 1956: Kröger and Vink, signs for faults.")
def time(c):
    page(c, FULL, 2.6)
    y0 = 3.3
    c.arrow((0.4, y0), (13.2, y0), color=EDGE, width=1.6)
    rows = ((1.3, "1799", ("Proust:", "a compound has", "fixed proportions"), 1), (3.1, "after 1800", ("Berthollet:", "any proportion", "is possible"), -1),
            (4.9, "1805", ("Dalton:", "whole atoms, so", "whole numbers"), 1), (6.9, "20th century", ("Kurnakov names", "daltonides and", "berthollides"), -1),
            (8.6, "1921", ("Vegard:", "the edge follows", "the mixture"), 1), (10.4, "1933", ("Jette and Foote", "measure wüstite", "and weigh it"), -1),
            (12.0, "1956", ("Kröger and Vink:", "signs for", "faults"), 1))
    for x, year, text, up in rows:
        ink = AMBER if "Berthollet" in text[0] or "Kurnakov" in text[0] else TEAL
        c.circle((x, y0), 0.12, fill=ink, color=ink)
        c.segment((x, y0 + 0.12 * up), (x, y0 + 0.75 * up), color=ink, width=1.0)
        words(c, x, y0 + (1.05 if up > 0 else -1.05), year, colour=ink)
        lines(c, x, y0 + (2.6 if up > 0 else -1.6), text, line=0.46)


@figure("m2-10-check-read-the-x", size=(WIDE, 1.65), aspect="auto", kind="drawing",
        alt="A table with four columns: x, empty places among 100 places for iron, ions with three charges for 100 oxide ions, percent of iron by mass. For x equal to 0.05 the row says 5, 10 and 76.8. For x equal to 0.10 three question marks stand there.")
def read(c):
    page(c, WIDE, 1.65)
    rows = (("$x$", "empty places", r"Fe$^{3+}$ ions for", "iron by mass"), ("", "of 100 for iron", r"100 O$^{2-}$ ions", "in percent"), ("0.05", "5", "10", f"{iron(0.05):.1f}"), ("0.10", "?", "?", "?"))
    xs, ys = (0.95, 3.55, 6.85, 9.7), (3.6, 3.12, 2.15, 1.1)
    for j, row in enumerate(rows):
        for x, t in zip(xs, row, strict=True):
            if t:
                words(c, x, ys[j], t, colour="mutedtext" if j < 2 else ROSE if t == "?" else "ink")
    c.segment((0.3, 2.7), (10.6, 2.7), color="ink", width=0.9)
    c.segment((0.3, 1.62), (10.6, 1.62), color=PALE, width=0.6)
    c.segment((0.3, 0.6), (10.6, 0.6), color=PALE, width=0.6)
