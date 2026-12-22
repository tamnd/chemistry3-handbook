"""P1, Chapter 9, fig:bon-pays-for-everything. From the elements to a crystal of salt: five steps to scale."""

from _p1_09 import STEPS, one

from chb.figlib import FULL, figure
from chb.figlib import elements as el

K = 7.6e-3
IN, OUT = el.role("heat in"), el.role("heat out")
NAMES = (r"\text{free the atoms of Na: }", r"\text{split }\tfrac12\,\mathrm{Cl_2}\text{: }", r"\text{take }e^-\text{ from Na: }",
         r"\text{give it to Cl: }", r"\text{the ions meet: }")
LEVELS = (r"\mathrm{Na(s) + \tfrac12\,Cl_2(g)}", r"\mathrm{Na(g) + \tfrac12\,Cl_2(g)}", r"\mathrm{Na(g) + Cl(g)}",
          r"\mathrm{Na^+(g) + Cl(g)}", r"\mathrm{Na^+(g) + Cl^-(g)}", r"\mathrm{NaCl(s)}")


@figure("p1-09-pays-for-everything", size=(FULL, 3.6), kind="energy-profile",
        alt="A ladder of energy, to scale, for one mole of salt. Three steps go up: 107.5 kJ to free the sodium atoms, "
            "121.3 kJ to split the chlorine, 495.8 kJ to take the electron. Two steps go down: 348.6 kJ when chlorine "
            "takes the electron, and 787.2 kJ when the ions meet and form the crystal, which lies 411.2 kJ below the "
            "elements.")
def pays_for_everything(c):
    at, x, w = 0.0, 0.0, 1.95
    c.path([(0, 0), (6 * w + 1.4, 0)], color="muted", width=0.7, dash="dashed")
    c.segment((x, 0), (x + w, 0), width=1.6)
    c.label((x + w / 2 + 0.2, 0), LEVELS[0], pos="below", gap=4, size="footnotesize")
    for i, (e, name) in enumerate(zip(STEPS.values(), NAMES, strict=True)):
        x += w
        up, colour = e > 0, IN if e > 0 else OUT
        c.arrow((x, K * at), (x, K * (at + e)), color=colour, width=2.2)
        c.label((x, K * (at + e * (0.5 if i < 4 else 0.35))), name + one(abs(e)), pos="left" if up else "right", color=colour, gap=5, size="footnotesize")
        at += e
        c.segment((x, K * at), (x + w, K * at), width=1.6)
        c.label((x + 0.05, K * at), LEVELS[i + 1], pos="above right" if i in (2, 3) else "below right", gap=3, size="footnotesize")
    x += w + 0.3
    c.arrow((x, 0), (x, K * at), color=OUT, width=1.2)
    c.text((x, K * at / 2), one(-at), pos="right", gap=4, color=OUT)
