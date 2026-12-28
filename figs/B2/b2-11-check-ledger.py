"""B2, Chapter 11, fig:mtc-check-ledger. The ledger of one pyruvate, with three empty places."""

from _b2_11 import GREY, LABEL, atp, page, say, tray
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-11-check-ledger", size=(FULL, H), kind="drawing",
        alt="A table for one pyruvate in a mitochondrion. Pyruvate to acetyl-CoA: one NADH. One turn of the cycle: three NADH, one FADH2 and one "
            "GTP. Below are three empty boxes with the numbers 1, 2 and 3: the hydrogen ions of all trays, the ATP at the limit with the GTP, and "
            "what is left for glycolysis when two pyruvate are taken from 34.5.")
def draw(c):
    page(c, FULL, H)
    say(c, 3.2, 6.35, "pyruvate to acetyl-CoA")
    say(c, 9.4, 6.35, "one turn of the cycle")
    tray(c, 3.2, 5.55, True, False, 0.3, "")
    say(c, 3.2, 4.95, "1 NADH")
    for k in range(3):
        tray(c, 6.9 + 0.75 * k, 5.55, True, False, 0.3, "")
    say(c, 7.65, 4.95, "3 NADH")
    tray(c, 10.2, 5.55, True, True, 0.3, "")
    say(c, 10.2, 4.95, "1 FADH₂")
    atp(c, 12.2, 5.5, 0.3, "")
    say(c, 12.2, 4.95, "1 GTP")
    c.segment((0.4, 4.4), (13.2, 4.4), width=0.9)
    for k, t in enumerate(("H⁺ that all these trays lift", "ATP at the limit, the GTP with it", "left for glycolysis: 34.5 less two pyruvate")):
        y = 3.65 - 1.15 * k
        c.circle((0.8, y), 0.26, fill="white", color=GREY, width=1.0)
        say(c, 0.8, y, str(k + 1))
        say(c, 1.35, y, t, "right")
        c.rounded_rect(10.2, y - 0.38, 12.9, y + 0.38, 0.08, fill="white", color=LABEL, width=1.4)
