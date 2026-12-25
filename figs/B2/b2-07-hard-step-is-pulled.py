"""B2, Chapter 7, fig:cit-hard-step. Step 8 and step 1, at the standard state and with little oxaloacetate."""

import math

from _b2_07 import FULL, GIBBS, SMALL, WRONG, figure, lines, page, say

H = 2.9
RT, UP, JOIN = 2.479, 2 * 96.485 * 0.15, -31.0              # kJ/mol; the join is counted as the break of a thioester
OXA = math.exp(-UP / RT) * 8                                # oxaloacetate for each malate, with eight NAD+ for each NADH; malate is 1 mmol/L
STEP8 = UP + RT * math.log(OXA / 8)
STEP1 = JOIN + RT * math.log(1e-4 / (OXA * 1e-3))           # citrate 0.1 mmol/L, as much free coenzyme A as acetyl coenzyme A
assert abs(UP - 28.95) < 0.01 and abs(STEP8) < 1e-9 and abs(OXA * 1000 - 0.068) < 0.001 and abs(STEP1 + 12.9) < 0.1


@figure("b2-07-hard-step-is-pulled", size=(FULL, H), kind="energy-profile",
        alt="Two pictures of levels on one scale of Gibbs energy. Left, everything at the standard state: malate at zero, oxaloacetate 29 kilojoule per mole higher, a wall, and citrate 2 below zero. Right, with 0.07 micromole per litre of oxaloacetate: malate and oxaloacetate at one level, and citrate 13 below them.")
def draw(c):
    page(c, FULL, H)
    y0, k = 3.0, 0.095
    c.segment((6.73, 0.3), (6.73, 7.0), color="#D5D9DE", width=0.8)
    for x, up, down, t in ((0.6, UP, JOIN, "all at the standard state"), (7.35, STEP8, STEP1, "0.07 µmol/L oxaloacetate")):
        say(c, x + 2.75, 7.0, t, color="mutedtext")
        top, low = y0 + k * up, y0 + k * (up + down)
        for u, y in ((0, y0), (2.0, top), (4.0, low)):
            c.segment((x + u, y), (x + u + 1.4, y), width=2.2)
        c.path([(x + 1.4, y0), (x + 2.0, top)], dash="dashed", color="muted", width=0.9)
        c.path([(x + 3.4, top), (x + 4.0, low)], dash="dashed", color="muted", width=0.9)
        say(c, x + 0.7, y0 - 0.35, "malate")
        say(c, x + 2.7, top + 0.35, "oxaloacetate")
        say(c, x + 4.7, low - 0.35, "citrate")
        c.arrow((x + 4.7, top), (x + 4.7, low + 0.06), color=GIBBS, width=1.8)
        c.path([(x + 3.4, top), (x + 5.0, top)], dash="dotted", color="muted", width=0.8)
        say(c, x + 4.85, (top + low) / 2, f"{down:.0f}".replace("-", "−"), "right", GIBBS)
    c.arrow((1.3, y0 + 0.08), (1.3, y0 + k * UP), color=WRONG, width=1.5)
    c.path([(1.0, y0 + k * UP), (2.6, y0 + k * UP)], dash="dotted", color="muted", width=0.8)
    say(c, 1.2, y0 + 1.4, "+29", "left", WRONG)
    lines(c, 3.35, 0.95, ["Step 8 is a wall. The numbers", "are in kJ/mol."], size=SMALL)
    lines(c, 10.1, 0.95, ["Step 8 is level. Step 1 falls, and it", "takes each oxaloacetate at once."], size=SMALL)
