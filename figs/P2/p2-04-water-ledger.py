"""P2, Chapter 4, fig:why-water-ledger. The energy of the formation of water in a flame and in the best machine."""

from _p2_04 import FORM, SURR, gibbs

from chb.figlib import FULL, figure, tint

DH, TDS, DG = gibbs(FORM)
assert (f"{DH:.2f}", f"{TDS:.2f}", f"{DG:.2f}") == ("-285.83", "-48.70", "-237.13")
K = 9.6 / 285.83


@figure("p2-04-water-ledger", size=(FULL, 1.95), aspect="equal", kind="graph",
        alt="Two long bars of the same length, 285.83 kilojoules for each mole of water. In a flame the whole bar is heat. In the "
            "best machine 237.13 is work and 48.70 is heat for the surroundings.")
def water_ledger(c):
    work = -DG * K
    for y, words in ((2.0, "flame"), (0.0, "best machine")):
        c.text((-0.3, y + 0.5), words, pos="left")
    for x0, x1, y, colour, word in ((0, 9.6, 2.0, SURR, "heat 285.83 kJ"), (0, work, 0.0, "accent", "work 237.13 kJ"),
                                    (work, 9.6, 0.0, SURR, "48.70")):
        c.path([(x0, y), (x1, y), (x1, y + 1), (x0, y + 1)], closed=True, fill=tint(colour, 0.55), color=colour, width=0.9)
        c.text(((x0 + x1) / 2, y + 0.5), word)
    c.segment((work, -0.25), (work, 1.8), color="muted", width=0.6, dash="dashed")
    c.text((work / 2, -0.45), "−ΔG°", color="accent")
    c.text(((work + 9.6) / 2, -0.45), "−T ΔS°", color=SURR)
    c.text((4.8, 3.4), "−ΔH° for one mole of water", color="muted")
