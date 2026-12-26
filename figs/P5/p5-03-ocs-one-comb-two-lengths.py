"""P5, Chapter 3, fig:rgd-ocs-unknown. The straight molecule O-C-S with two unknown lengths and one known number."""

from _p5_03 import FULL, GREY, TURN, WRONG, Z_C, Z_O, Z_S, atom, figure, page, say

H = 1.75
PM = 1 / 32


@figure("p5-03-ocs-one-comb-two-lengths", size=(FULL, H), kind="structure",
        alt="Oxygen, carbon and sulfur in a row. Two double arrows above the bonds carry the names r1 and r2 with a question mark. Below, a mark shows the middle of mass between carbon and sulfur. At the right stands the one known number, B = 6081.492 megahertz.")
def draw(c):
    page(c, FULL, H)
    mid, y = 5.9, 2.35
    o, m, s = mid - Z_O * PM, mid - Z_C * PM, mid + Z_S * PM
    c.segment((o, y + 0.07), (m, y + 0.07), color=GREY, width=1.6)
    c.segment((o, y - 0.07), (m, y - 0.07), color=GREY, width=1.6)
    c.segment((m, y + 0.07), (s, y + 0.07), color=GREY, width=1.6)
    c.segment((m, y - 0.07), (s, y - 0.07), color=GREY, width=1.6)
    for x, a in ((o, "O"), (m, "C"), (s, "S")):
        atom(c, x, y, a, r=0.34)
        c.segment((x, y + 0.45), (x, y + 1.05), color="light", width=0.8)
    for a, b, name in ((o, m, "$r_1$ = ?"), (m, s, "$r_2$ = ?")):
        c.arrow((a, y + 0.85), (b, y + 0.85), color=WRONG, width=1.1, both=True)
        say(c, (a + b) / 2, y + 1.25, name, pos="center", color=WRONG, size="normalsize")
    c.polygon([(mid, y - 0.12), (mid - 0.16, y - 0.42), (mid + 0.16, y - 0.42)], fill="ink", color="ink")
    say(c, mid, 1.55, "middle of mass", pos="center", color="mutedtext")
    c.arrow((m, 1.05), (mid, 1.05), color=GREY, width=0.9, both=True)
    say(c, (m + mid) / 2, 0.7, "52 pm", pos="center", color="mutedtext")
    c.segment((m, y - 0.45), (m, 0.95), color="light", width=0.8)
    c.segment((mid, 1.3), (mid, 0.95), color="light", width=0.8)
    c.rounded_rect(10.15, 1.55, 13.3, 3.2, 0.12, color=TURN, width=1.2)
    say(c, 11.72, 2.8, "known:", pos="center", color="mutedtext")
    say(c, 11.72, 2.2, "$B$ = 6081.492 MHz", pos="center", color=TURN)
