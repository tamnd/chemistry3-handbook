"""O1, Chapter 6, fig:mir-dia-differ. Melting points and solubilities of the forms of tartaric acid and of butenedioic acid. Tartaric
acid: the infobox of its page at Wikipedia; butenedioic acid: the records of maleic and fumaric acid at PubChem."""

from _o1_06 import IN, ONE, OTHER, grey, named, page, tint, words

from chb.figlib import FULL, figure

ROWS = ((named("2R,3R", "tartaric acid"), 169, 172, "1.33 kg in 1 L", ONE), (named("2S,3S", "tartaric acid"), 169, 172, "1.33 kg in 1 L", ONE),
        ("meso-tartaric acid", 165, 166, "1.25 kg in 1 L", IN), ("the racemate", 206, 206, "0.21 kg in 1 L", OTHER),
        ("maleic acid, \\emph{Z}", 131, 131, "0.78 kg in 1 L", IN), ("fumaric acid, \\emph{E}", 287, 287, "0.006 kg in 1 L", IN))


@figure("o1-06-diastereomers-differ", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Six rows with a bar for the melting point and the mass that dissolves in 1 L of water. (R,R)-tartaric acid 169 to 172 degrees and 1.33 "
            "kg, (S,S) the same, meso 165 to 166 degrees and 1.25 kg, the racemate 206 degrees and 0.21 kg, maleic acid 131 degrees and 0.78 kg, "
            "fumaric acid 287 degrees and 0.006 kg.")
def differ(c):
    page(c, FULL, 2.5)
    x0, k = 4.0, 0.0185
    grey(c, x0, 6.05, "melting point in °C", pos="right")
    grey(c, 10.75, 6.05, "dissolves in water", pos="right")
    assert ROWS[0][1:4] == ROWS[1][1:4]
    for i, (name, lo, hi, water, col) in enumerate(ROWS):
        y = 5.35 - 0.78 * i - (0.45 if i > 3 else 0)
        words(c, 0.1, y, name, pos="right")
        c.path([(x0, y - 0.2), (x0 + k * hi, y - 0.2), (x0 + k * hi, y + 0.2), (x0, y + 0.2)], closed=True, fill=tint(col, 0.5), color=col, width=0.9)
        words(c, x0 + k * hi + 0.12, y, f"{lo} to {hi}" if hi > lo else f"{lo}", pos="right")
        words(c, 10.75, y, water, pos="right")
    c.segment((0.1, 2.25), (13.3, 2.25), color="light", width=0.8)
