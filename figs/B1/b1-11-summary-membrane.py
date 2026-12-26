"""B1, Chapter 11, fig:lip-summary. Five steps from the molecule to the door."""

from _b1 import page
from _b1_11 import EDGE, GREY, ION, PROTEIN, SEA, TAIL, arrow, bow, heading, lipid, say, sheet, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.2
STEPS = (("shape", r"$p = v/(a\,l)$"), ("sheet", "no edge"), ("flow", r"$D$ = 1 µm²/s"), ("passage", r"$P = KD/l$"), ("door", "20 oily residues"))


@figure("b1-11-summary-membrane", size=(FULL, H), kind="drawing",
        alt="Five small pictures in a row. Shape: one sign with a head and two tails. Sheet: two layers of signs. Flow: a red sign in the upper layer with an arrow to the side. Passage: an ochre molecule goes through the sheet, and an ion turns back. Door: a protein with a channel, and an ion goes through.")
def f(c):
    page(c, FULL, H)
    y = 2.95
    for k, (name, words) in enumerate(STEPS):
        x = 0.1 + 2.67 * k
        m = x + 1.275
        c.polygon([(x, 1.15), (x + 2.55, 1.15), (x + 2.55, 4.75), (x, 4.75)], color=None, fill=SEA, layer=FILL)
        heading(c, m, 5.2, name)
        say(c, m, 0.65, words, GREY)
        if k == 0:
            lipid(c, (m, 4.0), -90, length=2.2, r=0.36, gap=0.36, bend=0.4, seed=3, width=2.0)
            continue
        c.polygon([(x, y - 0.95), (x + 2.55, y - 0.95), (x + 2.55, y + 0.95), (x, y + 0.95)], color=None, fill=tint(TAIL, 0.88))
        if k < 4:
            sheet(c, x + 0.22, x + 2.33, y, half=0.95, step=0.42, r=0.16, seed=k + 3, marks={("up", 2): EDGE} if k == 2 else None, leave=(("up", 4), ("low", 4)) if k == 3 else ())
        if k == 2:
            arrow(c, (m + 0.05, 4.4), (m + 0.95, 4.4), EDGE, 1.4)
        if k == 3:
            q = x + 0.22 + 2.11 * 4 / 5
            arrow(c, (q, 4.6), (q, 1.35), "#7C4A03", 2.4)
            c.circle((x + 0.5, 4.42), 0.15, color=ION, width=1.0, fill=tint(ION, 0.6))
            bow(c, (x + 0.68, 4.4), (x + 1.25, 4.62), -0.18, ION, 1.4)
        if k == 4:
            sheet(c, x + 0.17, x + 0.45, y, half=0.95, step=0.3, r=0.13, seed=9, width=1.0)
            sheet(c, x + 2.1, x + 2.38, y, half=0.95, step=0.3, r=0.13, seed=10, width=1.0)
            for s in (1, -1):
                c.polygon([(m + 0.6 * s, y + 1.2), (m + 0.22 * s, y + 1.2), (m + 0.22 * s, y - 1.2), (m + 0.6 * s, y - 1.2)], color=PROTEIN, width=1.1, fill=tint(PROTEIN, 0.6))
            arrow(c, (m, 4.55), (m, 1.4), ION, 1.6)
            c.circle((m, 3.4), 0.15, color=ION, width=1.0, fill=tint(ION, 0.6))
