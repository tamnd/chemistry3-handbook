"""P2, Chapter 4, fig:why-solution-hand-warmer. The ledger of iron that rusts: the heat pays for the entropy."""

from _p2_04 import RUST, SURR, gibbs

from chb.figlib import WIDE, figure, tint

DH, TDS, DG = gibbs(RUST)
WORDS = ("−1648.4", "+163.9", "−1484.5")
assert tuple(f"{x:+.1f}".replace("-", "−") for x in (DH, -TDS, DG)) == WORDS


@figure("p2-04-solution-hand-warmer", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="Three bars in kilojoules. The enthalpy change goes from 0 down to minus 1648.4. The entropy term starts there and goes up "
            "by only 163.9. The Gibbs energy change goes from 0 down to minus 1484.5.")
def solution_hand_warmer(c):
    c.view(-0.9, 10.2, -1950, 230)
    c.segment((-0.2, 0), (9.6, 0), width=0.8)
    c.text((-0.3, 0), "0", pos="left")
    for x, lo, hi, colour in ((0.3, DH, 0, SURR), (3.6, DH, DG, "accent"), (6.9, DG, 0, "ink")):
        c.polygon([(x, lo), (x + 1.9, lo), (x + 1.9, hi), (x, hi)], fill=tint(colour, 0.5), color=colour, width=0.8)
    c.segment((2.2, DH), (3.6, DH), color="muted", width=0.6, dash="dashed")
    c.segment((5.5, DG), (6.9, DG), color="muted", width=0.6, dash="dashed")
    c.arrow((1.25, -250), (1.25, -1400), color=SURR, width=1.2)
    c.text((1.25, DH), WORDS[0], pos="below")
    c.text((4.55, DH), WORDS[1], pos="below")
    c.text((7.85, DG), WORDS[2], pos="below")
    c.text((1.25, 0), "ΔH°", pos="above", color=SURR)
    c.text((4.55, DG), "−T ΔS°", pos="above", color="accent")
    c.text((7.85, 0), "ΔG°", pos="above")
