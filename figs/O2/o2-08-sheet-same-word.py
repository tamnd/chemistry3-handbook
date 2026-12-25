"""O2, Chapter 8, fig:mic-same-word. Eight places with the word A, L: who attacks and who leaves."""

from _o2_08 import FULL, IN, OUT, figure, go, page, panel, say, word
from _o2_sheet import arrow, cage, ce, tint

H = 3.05
ROWS = ((5, "R'NH2", "RCHO", "H2O", "RCH=NR'"), (7, "H2O", "RCH=NR'", "R'NH2", "RCHO"), (11, "Ph3P=CHR'", "RCHO", "Ph3P=O", "RCH=CHR'"),
        (12, "R'OH", "(RCO)2O", "RCO2^-", "RCO2R'"), (13, "R'OH", "RCO2H", "H2O", "RCO2R'"), (14, "HO^-", "RCO2R'", "R'O^-", "RCO2^-"),
        (15, "R\"NH2", "RCO2R'", "R'OH", "RCO-NHR\""), (16, "H2O", "RCO-NHR'", "R'NH2", "RCO2H"))


@figure("o2-08-sheet-same-word", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with eight rows. A blue column says who attacks, an orange column who leaves. 5: an amine attacks an aldehyde, water leaves, an imine stays. 7: water attacks an imine, the amine leaves. 11: an ylide attacks an aldehyde, the phosphorus group leaves with the oxygen atom. "
            "12: an alcohol, a carboxylate leaves. 13: an alcohol, water leaves. 14: hydroxide, an alkoxide leaves. 15: an amine, an alcohol leaves. 16: water, an amine leaves.")
def same(c):
    page(c, FULL, H)
    top, step = 6.85, 0.84
    panel(c, 1.0, 0.05, 4.1, 7.7, fill=tint(IN, 0.9))
    panel(c, 7.7, 0.05, 10.2, 7.7, fill=tint(OUT, 0.88))
    word(c, ["A"], 1.4, 7.33, 0.22)
    say(c, 1.75, 7.33, "attacks", IN, "right")
    word(c, ["L"], 8.1, 7.33, 0.22)
    say(c, 8.45, 7.33, "leaves", OUT, "right")
    say(c, 5.9, 7.33, "start", "mutedtext")
    say(c, 11.95, 7.33, "stays", "mutedtext")
    for n, (k, guest, start, out, end) in enumerate(ROWS):
        y = top - 0.35 - step * n
        if n:
            c.segment((0.1, y + step / 2), (13.36, y + step / 2), color="muted", width=0.5)
        cage(c, 0.5, y, k)
        say(c, 2.55, y, ce(guest), IN)
        go(c, (4.2, y), (4.85, y), IN, 1.4)
        say(c, 5.9, y, ce(start))
        go(c, (6.95, y), (7.6, y), OUT, 1.4)
        say(c, 8.95, y, ce(out), OUT)
        arrow(c, 10.4, y, 0.5)
        say(c, 12.15, y, ce(end))
