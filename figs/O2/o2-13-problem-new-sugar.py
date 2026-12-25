"""O2, Chapter 13, fig:sug-problem-new. The five clues for the sugar as pictures, and two empty rings."""

from _o2_13 import ALPHA, BETA, CENTRE, GREY, OUT, Flat, group, key, page, panel, say, tile, tint

from chb.figlib import FULL, figure

H = 3.2
GAL, GLC = "#7A4FA3", CENTRE


@figure("o2-13-problem-new-sugar", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five small pictures. 1: the formula C12H22O11. 2: a key with β, and two rings, glucose and galactose. 3: a dial that runs, and a red-brown spot for the copper colour. 4: galactose unchanged and glucose with COOH. 5: a glucose ring with marks at carbon 2, 3 and 4 and none at carbon 6. Below, two empty flat rings with OH groups left out.")
def new(c):
    page(c, FULL, H)
    for n in range(5):
        x = 0.05 + 2.69 * n
        panel(c, x, 4.35, x + 2.6, 8.05)
        say(c, x + 0.25, 7.7, rf"\textbf{{{n + 1}}}")
    c.label((1.35, 6.2), r"\mathrm{C_{12}H_{22}O_{11}}", gap=0)
    key(c, 3.55, 7.1, "β", BETA, 0.9)
    for x, colour, words in ((3.4, GAL, "galactose"), (4.7, GLC, "glucose")):
        tile(c, (x, 5.75), 0.42, 30, colour, tint(colour, 0.75))
    c.segment((4.05, 6.45), (4.05, 5.1), color=GREY, width=1.0, dash="dashed")
    say(c, 4.03, 4.72, "one of each")
    c.circle((6.7, 6.55), 0.72, color=GREY, width=1.3, fill="white")
    c.path([(6.7, 6.55), (7.15, 6.95)], color=ALPHA, width=1.4, arrow="->")
    c.path([(6.7, 6.55), (6.7, 7.12)], color=GREY, width=0.9, dash="dotted")
    say(c, 6.75, 5.5, "the dial runs")
    c.circle((5.95, 4.92), 0.17, color="#B4532A", width=0.8, fill="#B4532A")
    say(c, 6.25, 4.92, "copper: yes", pos="right")
    tile(c, (8.85, 6.75), 0.42, 30, GAL, tint(GAL, 0.75))
    say(c, 9.4, 6.75, "same", pos="right")
    tile(c, (8.85, 5.35), 0.42, 30, GLC, tint(GLC, 0.75))
    group(c, (9.6, 5.35), "COOH")
    q = tile(c, (12.1, 6.2), 0.55, 0, GLC, "white", o=1)
    for k in (3, 4, 5):
        p = (q[k][0] + 0.32 * (q[k][0] - 12.1) / 0.55, q[k][1] + 0.32 * (q[k][1] - 6.2) / 0.55)
        c.segment(q[k], p, color=OUT, width=1.0)
        c.circle(p, 0.13, color=OUT, width=0.8, fill=OUT)
    c.segment(q[2], (q[2][0], q[2][1] + 0.45), color=GREY, width=1.2)
    say(c, q[2][0], q[2][1] + 0.65, "6", GREY)
    say(c, 12.1, 4.75, "marks: 2, 3, 4", OUT)
    empty = {k: ("", "") for k in (1, 2, 3, 4, 5)}
    for x, words, colour in ((3.4, "galactose", GAL), (10.0, "glucose", GLC)):
        Flat(c, x, 2.35, "glc", "b", 1.25, mark=False, change=empty)
        say(c, x, 0.7, words, colour)
    say(c, 6.73, 2.35, "?", GREY)
