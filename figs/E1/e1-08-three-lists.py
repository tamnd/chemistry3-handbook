"""E1, Chapter 8, fig:lau-three-lists. The backs of three invented packs for the lab on paper."""

from _e1 import page
from _e1_label import pack

from chb.figlib import FULL, figure

PACKS = (("FOR WHITE, 75 g", "box", "#0F6868", ("15 to 30 \\%: zeolites", "5 to 15 \\%: anionic", "surfactants, oxygen-", "based bleaching agents", "less than 5 \\%:", "non-ionic surfactants,",
                                              "polycarboxylates, soap", "Enzymes (protease,", "amylase, lipase,", "cellulase), optical", "brighteners, perfume")),
         ("COLOURS, 60 g", "bottle", "#B45309", ("5 to 15 \\%: anionic", "surfactants, non-ionic", "surfactants", "less than 5 \\%: soap,", "phosphonates", "Enzymes (protease,", "amylase), perfume,", "preservatives")),
         ("WOOL, 50 g", "bottle", "#86198F", ("5 to 15 \\%: non-ionic", "surfactants", "less than 5 \\%:", "anionic surfactants,", "amphoteric surfactants", "Perfume, preservatives")))


@figure("e1-08-three-lists", size=(FULL, 2.95), kind="drawing",
        alt="Three packs with their doses and lists. Powder for white, 75 g: 15 to 30 % zeolites; 5 to 15 % anionic surfactants, oxygen-based bleaching agents; less than 5 % non-ionic "
            "surfactants, polycarboxylates, soap; four enzymes, optical brighteners, perfume. Liquid for colours, 60 g: 5 to 15 % anionic, non-ionic surfactants; less than 5 % soap, "
            "phosphonates; two enzymes, perfume, preservatives. Liquid for wool, 50 g: 5 to 15 % non-ionic; less than 5 % anionic, amphoteric surfactants; perfume, preservatives.")
def lists(c):
    page(c, FULL, 2.95)
    for k, (name, kind, colour, lines) in enumerate(PACKS):
        pack(c, 0.1 + 4.5 * k, 0.15, 4.25, 6.7, name, lines, colour=colour, kind=kind)
