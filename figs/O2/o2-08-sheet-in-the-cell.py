"""O2, Chapter 8, fig:mic-in-the-cell. The places of the sheet that a living cell uses."""

from _o2_08 import FULL, figure, page, say
from _o2_sheet import cage, ce, tell, tint

H = 3.5
ROWS = ((2, "a ring of sugar closes", "RCHO", "RCH(OH)OR'"), (5, "retinal holds on to a lysine", "RCHO", "RCH=NR'"),
        (7, "retinal lets go again", "RCH=NR'", "RCHO"), (8, "a coenzyme gives a hydride", "R2CO", "R2CH-OH"),
        (17, "a small sugar goes by its enol", "RCH2-CO-R", "RCH=C(OH)R"), (19, "two halves of a sugar join", "C3~+~C3", "C6"),
        (20, "water leaves malate", "C(OH)-CH-CO", "C=C-CO"), (22, "a chain of fat grows", "RCO-S", "RCO-CH2-CO-S"),
        (23, "glutathione catches a guest", "C=C-CO", "RS-C-CH-CO"), (0, "water goes to the far end", "C=C-CO", "HO-C-CH-CO"))


@figure("o2-08-sheet-in-the-cell", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A pale cell with ten cards. Each card has the number of a place, its word, and what happens. 2: a ring of sugar closes. 5: retinal holds on to a lysine. 7: retinal lets go again. 8: a coenzyme gives a hydride. 17: a small sugar goes by its enol. 19: two halves of a sugar join. "
            "20: water leaves malate. 22: a chain of fat grows. 23: glutathione catches a guest. The tenth card has a plus and no number: water goes to the far end.")
def cell(c):
    page(c, FULL, H)
    c.rounded_rect(0.05, 0.05, 13.41, 8.84, 0.9, color="#B8860B", width=2.2, fill=tint("#E3C440", 0.86))
    wide, high = 6.3, 1.6
    for n, (k, words, start, end) in enumerate(ROWS):
        x0, y1 = 0.37 + (wide + 0.12) * (n // 5), 8.6 - (high + 0.06) * (n % 5)
        c.rounded_rect(x0, y1 - high, x0 + wide, y1, 0.12, color="muted", width=0.8, fill="white")
        up, down = y1 - 0.48, y1 - 1.14
        cage(c, x0 + 0.45, up, k or "+")
        say(c, x0 + 0.9, up, words, "ink", "right")
        tell(c, k or "A", x0 + wide - 0.2, down, 0.185)
        say(c, x0 + 0.9, down, ce(start) + r" $\rightarrow$ " + ce(end), "mutedtext", "right")
