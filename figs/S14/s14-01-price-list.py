"""S14, Chapter 1, fig:tie-price-list. Ten bonds and what it costs to break one of each, in eV at 25 degrees C."""

from _s14_01 import MARK, PRICE, page, tint

from chb.figlib import FULL, figure

BONDS = sorted((b for b in PRICE if b != "F-F"), key=PRICE.get)
IN = {"I-I": "I_2", "Br-Br": "Br_2", "Cl-Cl": "Cl_2", "C-H": "CH_4", "H-Cl": "HCl", "H-H": "H_2", "O-H": "H_2O", "O=O": "O_2", "H-F": "HF", "N≡N": "N_2"}
SIGN = {"-": "{-}", "=": "{=}", "≡": r"{\equiv}"}
assert len(BONDS) == 10 and BONDS[0] == "I-I" and BONDS[-1] == "N≡N"


@figure("s14-01-price-list", size=(FULL, 2.95), kind="graph",
        alt="Ten bars, one for each bond, with the price of breaking one bond in eV: I-I 1.57, Br-Br 2.00, Cl-Cl 2.51, C-H 4.31, H-Cl 4.47, H-H 4.52, O-H "
            "4.80, O=O 5.17, H-F 5.91 and N-N with three lines 9.80.")
def prices(c):
    page(c, FULL, 2.95)
    x0, u, h = 3.1, 0.93, 0.62
    for t in range(0, 11, 2):
        c.segment((x0 + u * t, 0.75), (x0 + u * t, 0.8 + 10 * h), color="light", width=0.6)
        c.text((x0 + u * t, 0.5), str(t), pos="center", size="footnotesize")
    for k, b in enumerate(BONDS):
        y = 0.8 + h * k
        p = PRICE[b]
        c.path([(x0, y + 0.08), (x0 + u * p, y + 0.08), (x0 + u * p, y + h - 0.08), (x0, y + h - 0.08)], closed=True, color=MARK, width=0.8, fill=tint(MARK, 0.7))
        left, right = next(b.split(s) for s in SIGN if s in b)
        mark = next(s for s in SIGN if s in b)
        name = rf"\mathrm{{{left}}}{SIGN[mark]}\mathrm{{{right}}}"
        c.label((1.35, y + h / 2), name, pos="left")
        c.label((1.7, y + h / 2), rf"\mathrm{{{IN[b]}}}", pos="right", color="mutedtext")
        c.text((x0 + u * p, y + h / 2), f"{p:.2f}", pos="right")
    c.segment((x0, 0.75), (x0, 0.8 + 10 * h), color="ink", width=0.9)
    c.text((x0 + u * 10 + 0.2, 0.5), "eV", pos="right", size="footnotesize")
    c.text((1.35, 7.25), "bond", pos="left", size="footnotesize", color="mutedtext")
    c.text((1.7, 7.25), "in", pos="right", size="footnotesize", color="mutedtext")
    c.text((x0, 7.25), "price of one bond", pos="right", size="footnotesize", color="mutedtext")
