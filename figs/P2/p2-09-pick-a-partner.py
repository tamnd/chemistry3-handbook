"""P2, Chapter 9, fig:buf-pick-a-partner. The bands of pH in which seven pairs make a good buffer."""

from _p2_08 import PKA
from _p2_09 import ACID, BASE

from chb.figlib import FULL, figure, tint

PAIRS = (("HCOOH", "\\mathrm{HCOO^-}", "\\mathrm{HCOOH}", PKA["HCOOH"]),
         ("CH3COOH", "\\mathrm{CH_3COO^-}", "\\mathrm{CH_3COOH}", PKA["CH3COOH"]),
         ("citrate", "\\mathrm{C_6H_5O_7^{3-}}", "\\mathrm{C_6H_6O_7^{2-}}", 5.68),
         ("CO2", "\\mathrm{HCO_3^-}", "\\mathrm{CO_2 + H_2O}", PKA["CO2"]),
         ("H2PO4-", "\\mathrm{HPO_4^{2-}}", "\\mathrm{H_2PO_4^-}", PKA["H2PO4-"]),
         ("NH4+", "\\mathrm{NH_3}", "\\mathrm{NH_4^+}", PKA["NH4+"]),
         ("HCO3-", "\\mathrm{CO_3^{2-}}", "\\mathrm{HCO_3^-}", PKA["HCO3-"]))


@figure("p2-09-pick-a-partner", size=(FULL, 2.6), kind="graph", aspect="auto",
        alt="A scale of pH from 2 to 12 with seven horizontal bars, each from one step below to one step above a pKa: "
            "methanoic acid 3.74, ethanoic acid 4.76, hydrogencitrate 5.68, carbon dioxide 6.37, dihydrogenphosphate 7.21, "
            "ammonium 9.25, hydrogencarbonate 10.33. Between 8.2 and 8.25 no bar is there.")
def pick_a_partner(c):
    n = len(PAIRS)
    for k in range(2, 13):
        c.segment((k, 0), (k, n), color="light", width=0.6)
        c.label((k, -0.1), str(k), pos="below", gap=0, tick=True)
    c.segment((2, 0), (12, 0), width=0.9)
    c.label((12.35, 0), "\\mathrm{pH}", pos="right", gap=0)
    for i, (_, base, acid, pk) in enumerate(PAIRS):
        y = n - 0.5 - i
        for x0, x1, col in ((pk - 1, pk, ACID), (pk, pk + 1, BASE)):
            c.path([(x0, y - 0.24), (x1, y - 0.24), (x1, y + 0.24), (x0, y + 0.24)], closed=True, fill=tint(col, 0.55),
                   color=None)
        c.path([(pk - 1, y - 0.24), (pk + 1, y - 0.24), (pk + 1, y + 0.24), (pk - 1, y + 0.24)], closed=True, width=0.7)
        c.segment((pk, y - 0.36), (pk, y + 0.36), width=1.4)
        c.label((pk - 1.1, y), acid, pos="left", gap=0, tick=True, color=ACID)
        c.label((pk + 1.1, y), base, pos="right", gap=0, tick=True, color=BASE)
        c.label((pk + 0.5, y), f"{pk:.2f}", pos="center", tick=True)
    c.view(0.8, 13.0, -0.7, n + 0.1)
