"""P2, Chapter 8, fig:pro-pka-ruler. Fifteen acids and their bases on one ruler of pKa."""

from _p2_08 import ACID, BASE, PKA, PROTON

from chb.figlib import FULL, figure, tint

NAMES = {                                              # the acid and its base, as the page prints them
    "HSO4-": ("HSO_4^-", "SO_4^{2-}"), "H3PO4": ("H_3PO_4", "H_2PO_4^-"), "HF": ("HF", "F^-"),
    "CO2": ("CO_2 + H_2O", "HCO_3^-"), "H2PO4-": ("H_2PO_4^-", "HPO_4^{2-}"), "NH4+": ("NH_4^+", "NH_3"),
    "HCO3-": ("HCO_3^-", "CO_3^{2-}"), "HPO4^2-": ("HPO_4^{2-}", "PO_4^{3-}"), "CCl3COOH": ("CCl_3COOH", "CCl_3COO^-"),
    "CH2ClCOOH": ("CH_2ClCOOH", "CH_2ClCOO^-"), "HCOOH": ("HCOOH", "HCOO^-"), "C6H5COOH": ("C_6H_5COOH", "C_6H_5COO^-"),
    "CH3COOH": ("CH_3COOH", "CH_3COO^-"), "C6H5OH": ("C_6H_5OH", "C_6H_5O^-"),
    "CH3NH3+": ("CH_3NH_3^+", "CH_3NH_2")}
STEP = 0.68                                            # the least distance between two lines of text


def spread(values):
    """Heights of the names near their values, with at least STEP between two of them."""
    y = sorted(values)
    for _ in range(4000):
        for i in range(len(y) - 1):
            d = STEP - (y[i + 1] - y[i])
            if d > 1e-6:
                y[i] -= d / 2
                y[i + 1] += d / 2
    return y


@figure("p2-08-pka-ruler", size=(FULL, 3.6), kind="graph", aspect="auto",
        alt="A vertical ruler of pKa from 0 to 14, with fifteen acids at the left and their bases at the right. The "
            "strongest acid of the list, trichloroethanoic acid, is at 0.51, ethanoic acid at 4.76, the ammonium ion at "
            "9.25 and the hydrogenphosphate ion at 12.34. H3O+ is at 0 and water at 14. A second scale at the right "
            "gives pKb, which runs the other way.")
def pka_ruler(c):
    c.path([(-0.16, 0), (0.16, 0), (0.16, 14), (-0.16, 14)], closed=True, width=0.9, fill="#F4F6F8")
    for k in range(15):
        c.segment((-0.16, k), (0.16, k), width=0.6)
    rows = sorted(PKA.items(), key=lambda kv: kv[1])
    for (acid, v), y in zip(rows, spread(PKA.values()), strict=True):
        a, b = NAMES[acid]
        hot = acid == "CH3COOH"
        for s, name in ((-1, a), (1, b)):
            col = ACID if s < 0 else BASE
            c.segment((s * 0.16, v), (s * 0.75, y), color=col, width=0.5)
            c.label((s * 2.0, y), f"\\mathrm{{{name}}}", pos="left" if s < 0 else "right", color=col if hot else "ink", gap=0)
        c.label((-0.8, y), f"{v:.2f}", pos="left", gap=0, tick=True)
        c.label((0.8, y), f"{14 - v:.2f}", pos="right", gap=0, tick=True)
        c.point((0, v), color=PROTON, r=1.8)
    for v, a, b in ((0, "H_3O^+", "H_2O"), (14, "H_2O", "OH^-")):
        y = v - 0.12 if v == 0 else v + 0.12
        for s, name in ((-1, a), (1, b)):
            c.label((s * 2.0, y), f"\\mathbf{{{name}}}", pos="left" if s < 0 else "right", gap=0)
        c.label((-0.8, y), f"{v}", pos="left", gap=0, tick=True)
        c.label((0.8, y), f"{14 - v}", pos="right", gap=0, tick=True)
    c.text((-2.7, 15.0), "acid", color=ACID)
    c.text((2.7, 15.0), "its base", color=BASE)
    c.label((-1.1, 15.0), "\\mathrm{p}K_\\mathrm{a}")
    c.label((1.1, 15.0), "\\mathrm{p}K_\\mathrm{b}")
    for s, words, col in ((-1, "stronger acid", ACID), (1, "stronger base", BASE)):
        lo, hi = (12.5, 1.5)
        a, b = ((s * 5.3, lo), (s * 5.3, hi)) if s < 0 else ((s * 5.3, hi), (s * 5.3, lo))
        c.segment(a, b, color=col, width=1.1, arrow="->")
        c.text((s * 5.3, b[1] - 0.45 if s < 0 else b[1] + 0.45), words, color=col, tick=True)
    c.view(-6.3, 6.3, -0.8, 15.5)
