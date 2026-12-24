"""O2, Chapter 1, fig:mov-grey. The way of an ester with water and acid with each step, and below it with the protons in grey."""

from _o2 import TRAFFIC, move, page
from _o2_01 import say, shape

from chb.figlib import FULL, figure, molecules

H = 2.75
S, L = 0.866, 0.5
FLAT = {"m": (-S, -L), "o": (S, -L), "e": (2 * S, 0)}
# each frame of the way: SMILES and places; the first atom is the CH3 of the acetyl group
WAY = [
    shape("ester", "CC(=O)OC", [(-S, -L), (0, 0), (0, 1), (S, -L), (2 * S, 0)]),
    shape("ester with a proton", "CC(=[OH+])OC", [(-S, -L), (0, 0), (0, 1), (S, -L), (2 * S, 0)]),
    shape("first adduct", "CC(O)([OH2+])OC", [(-S, -L), (0, 0), (0, 1), (-0.35, -0.94), (S, -L), (2 * S, 0)]),
    shape("adduct", "CC(O)(O)OC", [(-S, -L), (0, 0), (0, 1), (-0.35, -0.94), (S, -L), (2 * S, 0)]),
    shape("adduct with a proton", "CC(O)(O)[OH+]C", [(-S, -L), (0, 0), (0, 1), (-0.35, -0.94), (S, -L), (2 * S, 0)]),
    shape("acid with a proton", "CC(=[OH+])O", [(-S, -L), (0, 0), (0, 1), (S, -L)]),
    shape("acid", "CC(=O)O", [(-S, -L), (0, 0), (0, 1), (S, -L)])]
BEFORE = ("H^+", "H_2O", "-H^+", "H^+", "-CH_3OH", "-H^+")
SPOT = (0.5, 2.44, 4.4, 6.42, 8.36, 10.42, 12.05)          # the CH3 end of each frame
B = 0.6


@figure("o2-01-protons-in-grey", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows with the same seven drawings. In the upper row each arrow has its words: an ester takes a proton, water adds, a proton goes away, a proton comes to the OCH3 group, methanol leaves, a proton goes away, and an acid is left. "
            "In the lower row the four steps of protons and the drawings between them are grey. The second arrow has the letter A and the fifth one the letter L.")
def grey(c):
    page(c, FULL, H)
    for y, row in ((5.0, 1), (1.6, 2)):
        for k, m in enumerate(WAY):
            pale = row == 2 and k not in (0, 3, 6)
            molecules.skeletal(c, m, (SPOT[k], y - L * B), B, color=TRAFFIC if pale else None)
        for k in range(6):
            wide = 0.52
            x = (SPOT[k] + SPOT[k + 1]) / 2 + (0.42 if k < 5 else 0.36)
            named = k in (1, 4)
            ink = "ink" if row == 1 or named else TRAFFIC
            c.arrow((x - wide / 2, y + 0.25), (x + wide / 2, y + 0.25), color=ink, width=0.9 if ink == "ink" else 0.8)
            if row == 1:
                c.label((x, y + (0.62 if k != 4 else 0.62)), f"\\scriptstyle\\mathrm{{{BEFORE[k]}}}", pos="center")
            elif named:
                move(c, "A" if k == 1 else "L", x, y + 0.72, r=0.25)
    say(c, 0.05, 6.55, "each step", "mutedtext", "right")
    c.segment((0.1, 3.35), (13.36, 3.35), color="light", width=0.8)
    say(c, 0.05, 3.0, "only the moves", "mutedtext", "right")
