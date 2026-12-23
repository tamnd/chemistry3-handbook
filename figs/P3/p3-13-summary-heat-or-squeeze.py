"""P3, Chapter 13, fig:sqz-summary-heat-or-squeeze. Heat changes K, pressure changes the quotient."""

from _p3_13 import AMMO, GOLD, LEAF, PLUM, ROSE, SKY, lines, page
from _p3_ideas import box, link

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-13-summary-heat-or-squeeze", size=(FULL, 3.2), kind="drawing",
        alt="A map of ideas. Heat goes to K, with the slope minus the heat of reaction over R. Pressure goes to the quotient, "
            "with the power delta nu. The two are compared. If Q is below K more product forms, if it is above K product "
            "breaks up, until they are equal. A side box says that argon counts only when it thins the others out.")
def summary_heat_or_squeeze(c):
    page(c, FULL, 3.2)
    heat = box(c, 1.9, 7.0, 2.9, 1.1, ["heat it"], ROSE, strong=True)
    press = box(c, 11.5, 7.0, 2.9, 1.1, ["squeeze it"], SKY, strong=True)
    k = box(c, 1.9, 4.2, 2.9, 1.1, ["$K$ changes"], ROSE)
    q = box(c, 11.5, 4.2, 2.9, 1.1, ["$Q_\\mathrm{r}$ changes"], SKY)
    both = box(c, 6.7, 4.2, 3.5, 1.3, ["the mixture moves", "until $Q_\\mathrm{r} = K$"], AMMO, strong=True)
    link(c, heat, k, "$-\\Delta H^\\circ/R$", side=1)
    link(c, press, q, "$f^{\\,\\Delta\\nu}$", side=-1)
    link(c, k, both)
    link(c, q, both)
    less = box(c, 4.0, 1.2, 4.2, 1.1, ["$Q_\\mathrm{r} < K$: more ammonia"], LEAF)
    more = box(c, 9.4, 1.2, 4.2, 1.1, ["$Q_\\mathrm{r} > K$: less ammonia"], GOLD)
    link(c, both, less)
    link(c, both, more)
    lines(c, (6.7, 7.25), ("real gases: $K_\\phi$ goes", "along with $Q_\\mathrm{r}$"), color=PLUM)
