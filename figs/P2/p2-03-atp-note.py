"""P2, Chapter 3, fig:hea-atp. Water splits ATP: the step that was measured, and a station whose height is not known here."""

from _p2_03 import HEAT_IN, HEAT_OUT, step

from chb.figlib import WIDE, figure

STEP = -20.5             # kJ/mol, with 0.4 to each side: Gajewski, Steckler and Goldberg 1986
UNIT = 18.0              # kJ/mol for one centimetre of the drawing


def cut(c, x, y):
    """Two short lines across an arrow: a part of its length is left out."""
    c.polygon([(x - 0.2, y - 0.16), (x + 0.2, y), (x + 0.2, y + 0.16), (x - 0.2, y)], fill="white", color="none", width=0)
    for d in (0, 0.16):
        c.segment((x - 0.25, y - 0.18 + d), (x + 0.25, y + 0.02 + d), width=0.8)


@figure("p2-03-atp-note", size=(WIDE, 2.7), kind="energy-profile",
        alt="A ladder of enthalpy. ATP with water stands on the left. The products ADP, hydrogen phosphate and a hydrogen ion "
            "stand on the right, 20.5 kilojoules for each mole lower. High above both is a dashed level: old bonds broken, "
            "new ones not made yet. A cut arrow leads up to it, marked cost, and a cut arrow down from it, marked pay.")
def atp_note(c):
    end, top = STEP / UNIT, 3.0
    step(c, 0, 4.2, 0, r"\mathrm{ATP^{4-} + H_2O}", pos="below")
    step(c, 5.6, 10.6, end, r"\mathrm{ADP^{3-} + HPO_4^{2-} + H^+}", pos="below")
    c.segment((1.8, top), (8.8, top), dash="dashed", width=1.0)
    c.text((5.3, top), "old bonds broken, new ones not yet made", pos="above", gap=3)
    c.arrow((3.0, 0), (3.0, top), color=HEAT_IN, width=1.8)
    c.arrow((7.4, top), (7.4, end), color=HEAT_OUT, width=1.8)
    cut(c, 3.0, 1.75)
    cut(c, 7.4, 1.75)
    c.text((3.2, 0.9), "costs", pos="right", color=HEAT_IN)
    c.text((7.2, 0.9), "pays more", pos="left", color=HEAT_OUT)
    c.helper((4.2, 0), (10.6, 0))
    c.arrow((9.6, 0), (9.6, end), color=HEAT_OUT, width=1.4)
    c.label((9.75, end / 2), r"-20.5\pm 0.4\ \mathrm{kJ/mol}", pos="right", color=HEAT_OUT, gap=1)
