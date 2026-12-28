"""I3, Chapter 1: bars, sheets and lines of time. fig:snd-shares, fig:snd-check-formula, fig:snd-allows, fig:snd-check-distances, fig:snd-cards,
fig:snd-summary, fig:snd-story."""

from _i3 import (
    CARBON,
    HYDROGEN,
    METAL,
    OTHER,
    RIGHT,
    SHORE,
    SOFT,
    bold,
    cross,
    page,
    say,
)
from _i3_01 import table
from chb.figlib import FULL, figure, tint

AS = {"Fe": "55.85", "C": "12.01", "H": "1.008"}
MASS = {"Fe": 55.845, "C": 12.011, "H": 1.008}
HUE = {"Fe": METAL, "C": CARBON, "H": HYDROGEN}


def ring_mark(c, x, y, r=0.17):
    c.circle((x, y), r, color=RIGHT, width=2.0)


def ask(c, x, y):
    say(c, x, y, bold("?"), size="large", color="#B45309")


@figure("i3-01-shares-to-atoms", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Three bars: iron 30.0 percent, carbon 64.6 percent, hydrogen 5.4 percent. Beside each bar the share divided by the mass of the atom and the count: 1 "
            "iron, 10 carbon, 10 hydrogen.")
def shares(c):
    page(c, FULL, 2.2)
    say(c, 3.7, 5.2, "share of the mass", color="mutedtext")
    say(c, 8.7, 5.2, "divided by the atom", color="mutedtext")
    say(c, 12.0, 5.2, "atoms", color="mutedtext")
    for k, (s, name, share, count) in enumerate((("Fe", "iron", 30.0, 1), ("C", "carbon", 64.6, 10), ("H", "hydrogen", 5.4, 10))):
        y = 4.1 - 1.35 * k
        say(c, 0.2, y, name, pos="right")
        c.rounded_rect(1.9, y - 0.34, 1.9 + 0.063 * share, y + 0.34, 0.04, color=HUE[s], width=1.0, fill=tint(HUE[s], 0.55))
        say(c, 2.0 + 0.063 * share, y, rf"{share} \%", pos="right")
        say(c, 8.7, y, rf"{share} / {AS[s]} = {share / MASS[s]:.3f}")
        c.arrow((10.45, y), (11.1, y), color=SHORE, width=1.1)
        for j in range(count):
            c.circle((11.45 + 0.27 * (j % 5), y + (0.14 if count > 1 and j < 5 else -0.14 if count > 1 else 0)), 0.1, fill=tint(HUE[s], 0.4), color=HUE[s], width=0.9)
        say(c, 13.36, y, bold(str(count)), pos="left")
        assert round(share / MASS[s] / (30.0 / MASS["Fe"])) == count


@figure("i3-01-check-the-formula", size=(FULL, 1.7), aspect="auto", kind="graph",
        alt="Three bars for another solid: the metal 43.7 percent, carbon 51.9 percent, hydrogen 4.4 percent.")
def check_formula(c):
    page(c, FULL, 1.7)
    for k, (s, name, share) in enumerate((("Fe", "the metal", 43.7), ("C", "carbon", 51.9), ("H", "hydrogen", 4.4))):
        y = 3.55 - 1.3 * k
        say(c, 0.6, y, name, pos="right")
        c.rounded_rect(2.9, y - 0.36, 2.9 + 0.15 * share, y + 0.36, 0.04, color=HUE[s], width=1.0, fill=tint(HUE[s], 0.55))
        say(c, 3.05 + 0.15 * share, y, rf"{share} \%", pos="right")


@figure("i3-01-what-each-measurement-allows", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table with three measurements and two drawings. Kinds of hydrogen: tied not allowed, sandwich allowed. Magnet: no clear answer for both. Dipole: tied "
            "no clear answer, sandwich allowed.")
def allows(c):
    page(c, FULL, 1.95)
    rows = [("measurement", "result", "tied", "sandwich"), ("kinds of hydrogen", "one", "", ""), ("magnet", "moment 0", "", ""), ("dipole", "0", "", "")]
    table(c, 0.3, 4.75, (4.6, 3.2, 2.5, 2.5), rows, h=0.84, size="normalsize")
    for k, pair in enumerate(("xo", "??", "?o")):
        for j, sign in enumerate(pair):
            x, y = 9.35 + 2.5 * j, 4.75 - 0.84 * (k + 1.5)
            {"x": cross, "o": ring_mark, "?": ask}[sign](c, x, y)
    cross(c, 0.75, 0.6, r=0.13)
    say(c, 1.05, 0.6, "not allowed", pos="right", size="small")
    ring_mark(c, 4.6, 0.6, r=0.14)
    say(c, 4.9, 0.6, "allowed", pos="right", size="small")
    ask(c, 7.9, 0.6)
    say(c, 8.2, 0.6, "no clear answer", pos="right", size="small")


@figure("i3-01-check-read-the-distances", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="A table of three crystals. Ferrocene, 298 K, metal to carbon 204.5, height 165.3. Nickelocene 217.3 and 181.5. Dibenzenechromium 214.1 and 160.5, all in "
            "picometres.")
def distances(c):
    page(c, FULL, 1.5)
    rows = [("solid", "ring", "metal to C, pm", "height of ring, pm"), ("ferrocene, warm", "5 C", "204.5", "165.3"),
            ("nickelocene, warm", "5 C", "217.3", "181.5"), ("dibenzenechromium", "6 C", "214.1", "160.5")]
    table(c, 0.2, 3.55, (3.9, 1.6, 3.5, 4.0), rows, h=0.8, size="normalsize")


CARDS = ("analysis", "heat", "magnet", "infrared", "electric field", "crystal")


@figure("i3-01-summary-two-drawings", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A table of five questions. Kinds of hydrogen: tied 3, sandwich 1, measured 1. Neighbours of iron: 2, 10, 10. Dipole: depends, 0, 0. Moment: probably "
            "not 0, 0 with the ladder, 0. Turning: around one line, around the axis, a hill of 3.8.")
def summary(c):
    page(c, FULL, 2.3)
    rows = [("question", "tied", "sandwich", "measured"),
            ("kinds of hydrogen", "3", "1", "1"),
            ("carbon atoms next to iron", "2", "10", "10"),
            ("dipole", "depends on the angle", "0", "0"),
            ("moment", "probably not 0", "0, by the ladder", "0"),
            ("electrons counted at iron", "10", "18", "a count only")]
    table(c, 0.2, 5.6, (4.0, 3.4, 2.85, 2.75), rows, h=0.88, tone={1: tint(OTHER, 0.9), 2: tint(OTHER, 0.9)})


@figure("i3-01-story-1951-to-1973", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="A line of time. December 1951, the paper of Kealy and Pauson. Early 1952, the paper of Miller, Tebboth and Tremaine. April 1952, the sandwich, by "
            "Wilkinson, Rosenblum, Whiting and Woodward. 1973, the Nobel Prize for Fischer and Wilkinson.")
def story(c):
    page(c, FULL, 2.3)
    c.arrow((0.3, 3.0), (13.3, 3.0), color=METAL, width=1.6)
    rows = ((1.85, "December 1951", ("Kealy and Pauson:", "a new compound,", "drawn as tied"), 1),
            (4.75, "1952", ("Miller, Tebboth", "and Tremaine:", "the same solid"), -1),
            (7.65, "April 1952", ("Wilkinson and", "Woodward's group:", "the sandwich"), 1),
            (11.3, "1973", ("Fischer and Wilkinson:", "the Nobel Prize", "in Chemistry"), -1))
    for x, when, words, up in rows:
        c.circle((x, 3.0), 0.11, fill="white", color=METAL, width=1.6)
        low = 3.35 if up > 0 else 0.15
        c.segment((x, 3.0 + 0.11 * up), (x, 3.0 + 0.35 * up), color=SHORE, width=0.9)
        c.rounded_rect(x - 1.75, low, x + 1.75, low + 2.45, 0.12, color=SHORE, width=0.9, fill=SOFT)
        say(c, x, low + 2.08, bold(when))
        for k, w in enumerate(words):
            say(c, x, low + 1.5 - 0.5 * k, w, size="small")
    c.segment((9.35, 2.8), (9.5, 3.2), color="white", width=4.0)
    for d in (0, 0.16):
        c.segment((9.32 + d, 2.8), (9.46 + d, 3.2), color=METAL, width=1.2)


@figure("i3-01-cards-of-evidence", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="An empty sheet with six lines, one for each card, three columns for the drawings A, B and C, and a column for how sure you are.")
def cards(c):
    page(c, FULL, 2.75)
    rows = [("card", "A", "B", "C", "how sure"), *((f"{k + 1}. {w}", "", "", "", "") for k, w in enumerate(CARDS))]
    low = table(c, 0.2, 6.7, (5.6, 1.6, 1.6, 1.6, 2.6), rows, h=0.84)
    for x in (5.8, 7.4, 9.0, 10.6):
        c.segment((x, low), (x, 6.7), color=SHORE, width=0.7)
    say(c, 0.2, 0.4, "Write: a cross for no, a circle for yes, a question mark for no answer.", pos="right", color="mutedtext", size="small")

