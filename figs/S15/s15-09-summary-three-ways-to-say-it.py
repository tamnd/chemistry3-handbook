"""S15, Chapter 9, fig:mlr-page-to-keep. The drip with 9 g of salt in each litre, said in three ways."""

from _s15 import GREY, MARK, box, link, page
from _s15_09 import SALT, words

from chb.figlib import FULL, figure

assert f"{9.0 / SALT:.3f}" == "0.154"


@figure("s15-09-summary-three-ways-to-say-it", size=(FULL, 2.9), kind="drawing",
        alt="In the middle at the top: one litre of the drip has 9 g of salt. Three arrows lead down. Divided by the 1000 g of the whole it is 0.9 percent. "
            "In milligrams it is 9000 mg in each litre, nearly 9000 ppm. Divided by 58.44 g/mol it is 0.154 mol/L. Below: with more water the grams and the moles stay, and all three numbers fall.")
def f(c):
    page(c, FULL, 2.9)
    top = box(c, 6.67, 6.5, 5.6, 1.2, ["one litre of the drip", "9 g of salt"], colour="#B45309", strong=True)
    a = box(c, 2.2, 3.05, 3.9, 1.5, ["percent by mass", r"$w = 0.9\,\%$"], colour=GREY)
    b = box(c, 6.67, 3.05, 3.9, 1.5, ["small amounts", "9000 mg/L, 9000 ppm"], colour=GREY)
    d = box(c, 11.14, 3.05, 3.9, 1.5, ["concentration", r"$c = 0.154\ \mathrm{mol/L}$"], colour=MARK, strong=True)
    link(c, top, a, r"$\div$ 1000 g", side=-1)
    link(c, top, b, "in mg")
    link(c, top, d, r"$\div$ 58.44 g/mol")
    c.rounded_rect(0.35, 0.4, 13.0, 1.6, 0.1, color="muted", width=0.8)
    words(c, 6.67, 1.22, ["When you add water: the 9 g and the 0.154 mol stay,", "the volume grows, and all three numbers fall."])
