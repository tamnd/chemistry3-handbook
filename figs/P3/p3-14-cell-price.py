"""P3, Chapter 14, fig:cou-cell-price. What ATP pays at 37 °C against the ratio of ATP to ADP."""

from _p3_14 import FULL, GIBBS, GREY, PAY, UP, R, figure, math, page, pl, words

H = 3.2
KELVIN, STANDARD = 310.15, 31.0


def pays(decades, phosphate):
    """Gibbs energy given off in kJ/mol; the ratio ATP/ADP is 10 to the power decades, and phosphate is in mol/L."""
    return STANDARD + R * KELVIN / 1000 * (decades * math.log(10) - math.log(phosphate))


CELL = math.log10(3 / 0.4)
assert round(pays(CELL, 0.010), 1) == 48.1
assert round(pays(math.log10(8 / 0.009), 0.004), 1) == 62.7


@figure("p3-14-cell-price", size=(FULL, H), kind="graph",
        alt="What 1 mole of ATP pays, in kilojoules, against the ratio of ATP to ADP on a scale of powers of ten from 1 to 10,000. Three parallel straight lines rise by 5.9 for each factor of ten: phosphate 1, 4 and 10 millimoles per litre, the lowest strength on top. "
            "A dot at the ratio 7.5 and 48 kilojoules is a growing bacterium. A dashed line at 31 is the standard value.")
def price(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 4), (25, 75), box=(1.5, 0.95, 9.7, 7.1))
    f.axes(r"[\mathrm{ATP}]/[\mathrm{ADP}]", r"-\Delta G'", "", "kJ/mol", xticks=range(5), yticks=range(30, 71, 10), xticklabels=["1", "10", "100", "1000", "10{,}000"], over=0.25)
    c.segment(f(0, STANDARD), f(4, STANDARD), color="muted", width=1.0, dash="dashed")
    words(c, f(2, STANDARD - 2.2), "the standard value, all at 1 mol/L", colour="mutedtext", size="footnotesize")
    for phosphate, colour, dy in ((0.001, UP, 0.12), (0.004, GREY, 0.0), (0.010, PAY, -0.12)):
        f.curve(lambda d, p=phosphate: pays(d, p), 0, 4, color=colour, width=2.0)
        end = f(4, pays(4, phosphate))
        words(c, (end[0] + 0.1, end[1] + dy), f"phosphate {1000 * phosphate:.0f} mM", pos="right", colour=colour)
    c.points([f(CELL, pays(CELL, 0.010))], r=4, color=GIBBS)
    words(c, f(CELL + 0.1, pays(CELL, 0.010) - 3.5), "growing bacterium, 48", pos="right", colour=GIBBS)
