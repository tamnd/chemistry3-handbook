"""P2, Chapter 4, fig:why-cold-pack-ledger. The enthalpy of the cold pack goes up, the entropy term goes further down."""

from _p2_04 import PACK, SURR, gibbs

from chb.figlib import WIDE, figure, tint

DH, TDS, DG = gibbs(PACK)
assert (f"{DH:.2f}", f"{TDS:.2f}", f"{DG:.2f}") == ("25.69", "32.41", "-6.72")


@figure("p2-04-cold-pack-ledger", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Three bars in kilojoules for each mole. The first goes from 0 up to 25.69, the enthalpy change. The second starts at "
            "that height and goes down by 32.41, T times the entropy change. It ends below zero. The third bar goes from 0 down to "
            "minus 6.72, the change of the Gibbs energy.")
def cold_pack_ledger(c):
    c.view(-0.9, 10.2, -12, 31)
    c.segment((-0.2, 0), (9.6, 0), width=0.8)
    c.text((-0.3, 0), "0", pos="left")
    for x, lo, hi, colour in ((0.3, 0, DH, SURR), (3.6, DG, DH, "accent"), (6.9, DG, 0, "ink")):
        c.polygon([(x, lo), (x + 1.9, lo), (x + 1.9, hi), (x, hi)], fill=tint(colour, 0.5), color=colour, width=0.8)
    c.segment((2.2, DH), (3.6, DH), color="muted", width=0.6, dash="dashed")
    c.segment((5.5, DG), (6.9, DG), color="muted", width=0.6, dash="dashed")
    c.arrow((1.25, 3), (1.25, DH - 7.5), color=SURR, width=1.2)
    c.arrow((4.55, DH - 7.5), (4.55, DG + 3), color="accent", width=1.2)
    c.text((1.25, DH - 3.6), "+25.69", pos="center")
    c.text((4.55, DH - 3.6), "−32.41", pos="center")
    c.text((7.85, DG / 2), "−6.72", pos="center")
    c.text((1.25, DH), "ΔH°", pos="above", color=SURR)
    c.text((4.55, DH), "−T ΔS°", pos="above", color="accent")
    c.text((7.85, 0), "ΔG°", pos="above")
