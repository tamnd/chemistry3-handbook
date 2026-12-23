"""P3, Chapter 5, fig:low-summary. From the first joule to a table, and from the table to a reaction."""

from _p3_05 import ENTROPY, GIBBS, HEAT, MATTER, STOCK, WORK, page, words
from _p3_ideas import box, link

from chb.figlib import FULL, figure


@figure("p3-05-summary-down-to-zero", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A map. A perfect crystal at zero has the entropy zero. Then come the T cubed law near zero, the area under C over T, and the jumps at melting and boiling. All of it gives the table of entropies at 25 degrees. A rest of frozen "
            "patterns goes into the table too. From the table one gets the entropy change of a reaction, and this is the slope of its Gibbs energy.")
def summary(c):
    page(c, FULL, 3.4)
    top = [box(c, 1.65 + 3.38 * k, 7.6, 2.75, 1.4, lines, col) for k, (lines, col) in enumerate((
        (["a perfect crystal", r"$S = 0$ at 0 K"], ENTROPY), ([r"near zero: $C \propto T^3$", r"$S = \frac{1}{3}C_p$"], WORK),
        (["the area", r"under $C_p/T$"], HEAT), (["the jumps", r"$\Delta H/T$"], HEAT)))]
    for a, b in zip(top, top[1:]):
        link(c, a, b, "")
    t = box(c, 8.4, 4.5, 6.1, 1.4, [r"the table, $S^\circ_\mathrm{m}$ at 25 °C", "the elements do not have zero"], STOCK, strong=True)
    link(c, top[3], t, "")
    words(c, 11.4, 6.05, "add all", STOCK, pos="right")
    r = box(c, 2.25, 4.5, 3.9, 1.4, ["a rest: patterns", r"frozen in, $R\ln w$"], MATTER)
    link(c, r, t, "")
    words(c, 4.78, 4.95, "add", MATTER)
    d = box(c, 3.3, 1.2, 6.0, 1.4, [r"$\Delta_\mathrm{r}S^\circ$: products minus reactants", "gas made: plus; gas lost: minus"], ENTROPY)
    g = box(c, 10.9, 1.2, 4.5, 1.4, [r"$\Delta_\mathrm{r}G^\circ$ against $T$", r"has the slope $-\Delta_\mathrm{r}S^\circ$"], GIBBS)
    link(c, t, d, "")
    link(c, d, g, "")
