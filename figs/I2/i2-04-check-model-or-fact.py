"""I2, Chapter 4, fig:cfs-check-model. Six cards to sort into measured and computed with charges."""

from _i2_04 import page
from chb.figlib import FULL, figure

CARDS = (("A", r"$+0.6$ and $-0.4$", "of the gap"), ("B", r"20,300 cm$^{-1}$", "titanium with six water"), ("C", "four ninths", "tetrahedron to octahedron"),
         ("D", "227 pm", "cobalt to chloride"), ("E", "0", "the gap with neutral ligands"), ("F", r"$2{,}805$ kJ/mol", r"$\mathrm{Zn^{2+}}$ and $\mathrm{2\,Cl^-}$ into water"))


@figure("i2-04-check-model-or-fact", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six cards. A: plus 0.6 and minus 0.4 of the gap. B: 20,300 per centimetre, titanium with six water. C: four ninths, tetrahedron to octahedron. D: 227 pm, cobalt "
            "to chloride. E: 0, the gap with neutral ligands. F: 2,805 kilojoules per mole, a zinc ion "
            "and two chloride ions into water.")
def check_model_or_fact(c):
    page(c, FULL, 1.75)
    for k, (letter, one, two) in enumerate(CARDS):
        x, y = 0.15 + 4.42 * (k % 3), 2.35 - 2.15 * (k // 3)
        c.rounded_rect(x, y, x + 4.25, y + 1.95, 0.12, color="muted", width=1.0, fill="white")
        c.text((x + 0.35, y + 1.6), rf"\textbf{{{letter}}}", gap=0)
        c.text((x + 2.12, y + 1.15), r"\strut " + one, gap=0)
        c.text((x + 2.12, y + 0.5), r"\strut " + two, gap=0, color="muted")
