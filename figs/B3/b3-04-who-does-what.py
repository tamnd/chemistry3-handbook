"""B3, Chapter 4, fig:rpl-who. Six parts of the fork by the bond that they open or make."""

from _b3 import RIGHT, WRONG, page
from _b3_01 import scissors, words
from _b3_04 import HELICASE, HOLD
from chb.figlib import FULL, figure

ROWS = (("helicase", "opens", "hydrogen bonds", "at the fork", HELICASE),
        ("primase", "makes", "bonds from P to O, in RNA", "where a piece begins", "#86198F"),
        ("polymerase", "makes", "bonds from P to O, in DNA", "at each growing end", HOLD),
        ("ring", "holds", "no bond", "around the helix", "#6B7280"),
        ("second polymerase", "cuts and makes", "bonds from P to O", "in the primers", HOLD),
        ("DNA ligase", "makes", "the last bond from P to O", "in the seams", "#1D4ED8"))


@figure("b3-04-who-does-what", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table with six rows. Helicase opens hydrogen bonds at the fork. Primase makes bonds from phosphorus to oxygen in RNA, the polymerase in DNA. The ring makes no bond and holds. The second polymerase cuts and makes in the primers. DNA ligase makes the last bond in the seams.")
def who(c):
    page(c, FULL, 2.55)
    xs = (0.95, 4.1, 6.5, 10.35)
    for x, t in zip(xs, ("part", "it", "which bond", "where"), strict=True):
        words(c, x, 6.0, t, "right", "mutedtext")
    c.segment((0.1, 5.68), (13.4, 5.68), color="ink", width=0.9)
    for j, (name, does, bond, where, ink) in enumerate(ROWS):
        y = 5.2 - 0.92 * j
        if name == "helicase":
            c.polygon([(0.3, y + 0.25), (0.3, y - 0.25), (0.68, y)], fill=ink, color="#78350F", width=0.8)
        elif name == "ring":
            c.circle((0.48, y), 0.2, fill="white", color=ink, width=3.2)
        elif name == "DNA ligase":
            c.segment((0.22, y), (0.74, y), color="#8FA8E3", width=4.0)
            c.circle((0.48, y), 0.11, fill=ink, color=None)
        else:
            c.rounded_rect(0.2, y - 0.2, 0.76, y + 0.2, 0.14, fill="#D3E6E6" if ink == HOLD else "#EAD7EC", color=ink, width=1.0)
            if name == "second polymerase":
                scissors(c, 0.62, y, 0.3, 0, WRONG)
        tint_of = {"opens": WRONG, "makes": RIGHT, "holds": "#6B7280", "cuts and makes": "ink"}[does]
        for x, t, colour in zip(xs, (name, does, bond, where), ("ink", tint_of, "ink", "mutedtext"), strict=True):
            words(c, x, y, t, "right", colour)
        c.segment((0.1, y - 0.46), (13.4, y - 0.46), color="#D5D9DE", width=0.6)
