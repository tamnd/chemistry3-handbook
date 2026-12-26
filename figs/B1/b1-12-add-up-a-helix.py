"""B1, Chapter 12, fig:dna-add-up. The sum over the neighbours of CGTTGA as a staircase, in kJ/mol at 37 °C."""

from _b1 import DNA, page, tint
from _b1_12 import GREY, HOT, SECOND, minus, other, parts, say, tile
from chb.figlib import FULL, figure

H, STRAND = 3.4, "CGTTGA"


@figure("b1-12-add-up-a-helix", size=(FULL, H), kind="graph",
        alt="A staircase of bars for the sum in kilojoules per mole. Above it stand the pairs of CGTTGA with its partner. From 0 the steps go down by 9.07 for CG, 6.09 for GT, 4.26 for TT, 6.12 for TG and 5.51 for GA, to minus 31.05. Then two orange bars go up by 4.05 and 4.31 for the two ends. The last level is minus 22.69.")
def f(c):
    page(c, FULL, H)
    rows = [(n, g) for n, _, _, g in parts(STRAND)]
    ends, inner = [rows[0], rows[-1]], rows[1:-1]
    x0, wide, top, k = 1.7, 1.36, 6.3, 0.155
    for i, letter in enumerate(STRAND):
        x = x0 + wide * i
        for y, a, ink in ((8.15, letter, DNA), (7.45, other(STRAND)[-1 - i], SECOND)):
            tile(c, (x - 0.3, y), a, ink, 0.55, 0.6)
    say(c, x0 - 0.45, 8.15, r"5$'$", GREY, "left")
    say(c, x0 - 0.45, 7.45, r"3$'$", GREY, "left")
    say(c, x0 + wide * 5 + 0.45, 8.15, r"3$'$", GREY, "right")
    say(c, x0 + wide * 5 + 0.45, 7.45, r"5$'$", GREY, "right")
    for t in (0, -10, -20, -30):
        c.segment((1.1, top + k * t), (13.2, top + k * t), color="light", width=0.5)
        c.text((1.0, top + k * t), minus(t), pos="left", gap=0)
    now = 0.0
    for i, (name, g) in enumerate([*inner, *ends]):
        x = x0 + wide * i + 0.12 + (0.3 if i > 4 else 0)
        w = wide - 0.24
        a, b = top + k * now, top + k * (now + g)
        c.polygon([(x, a), (x + w, a), (x + w, b), (x, b)], color=None, fill=tint(DNA, 0.25) if g < 0 else tint(HOT, 0.35))
        now += g
        if i < 6:
            c.segment((x + w, b), (x + w + 0.24 + (0.3 if i == 4 else 0), b), color=GREY, width=0.8, dash="dashed")
        if g < 0:
            say(c, x + w / 2, max(a, b) + 0.25, name if i else "", DNA)
            say(c, x + w / 2, min(a, b) - 0.25, minus(round(g, 2)))
            if not i:
                say(c, x + w / 2, a + 0.25, name, DNA)
        else:
            say(c, x + w / 2, max(a, b) + 0.25, f"+{g:.2f}", HOT)
            say(c, x + w / 2, min(a, b) - 0.3, f"end {name}", HOT)
    assert round(now, 2) == -22.69
    y = top + k * now
    x = x0 + wide * 7 + 0.18
    c.segment((x, y), (x + 1.35, y), color="ink", width=1.4)
    say(c, x + 0.72, y + 0.3, "the sum")
    say(c, x + 0.72, y - 0.3, minus(round(now, 2)))
    say(c, 1.1, 0.4, "Gibbs energy in kJ/mol", GREY, "right")
