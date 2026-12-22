"""P2, Chapter 2, fig:sol-exr-six-mixtures. For a problem: six pairs of clear solutions. Which of them turn cloudy?"""

from _p2_02 import CLEAR, glass

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

PAIRS = (("KCl", "Na2CO3"), ("CaCl2", "K2CO3"), ("AgNO3", "NaCl"), ("Na2SO4", "Mg(NO3)2"), ("Ca(NO3)2", "Na2CO3"),
         ("MgCl2", "NaOH"))


@figure("p2-02-problem-six-mixtures", size=(FULL, 1.75), kind="drawing",
        alt="Six glasses of clear liquid, numbered 1 to 6. Above each stand the two salts that were mixed: potassium "
            "chloride and sodium carbonate; calcium chloride and potassium carbonate; silver nitrate and sodium "
            "chloride; sodium sulfate and magnesium nitrate; calcium nitrate and sodium carbonate; magnesium chloride "
            "and sodium hydroxide.")
def six_mixtures(c):
    for k, (a, b) in enumerate(PAIRS):
        x = 4.5 * k
        glass(c, x + 0.6, 0, 2.7, 3.6, 0.7, fill=CLEAR)
        c.label((x + 1.95, 5.9), ch.tex(a), pos="center")
        c.label((x + 1.95, 4.75), "+\\ " + ch.tex(b), pos="center")
        c.text((x + 1.95, -0.65), str(k + 1))
