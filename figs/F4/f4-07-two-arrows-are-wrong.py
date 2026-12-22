"""F4, Chapter 7, fig:arr-two-arrows-are-wrong. Five lines with a wrong arrow on the left, and mended on the right."""

from _f4_arrows import WRONG, arrow
from _f4_tags import cross, hook, page

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

H = 3.2
ROWS = [(r"\mathrm{H_2O}", r"\mathrm{H^+} + \mathrm{OH^-}", "one-way", "both-ways", "in a glass of water"),
        (r"\mathrm{H_2O(s)}", r"\mathrm{H_2O(l)}", "one-way", "both-ways", "at 0 °C"),
        (r"\mathrm{CH_4} + 2\,\mathrm{O_2}", r"\mathrm{CO_2} + 2\,\mathrm{H_2O}", "both-ways", "one-way", "in a flame"),
        (None, None, "both-ways", "resonance", "ozone"),
        (r"\mathrm{N_2O_4}", r"2\,\mathrm{NO_2}", "resonance", "both-ways", "in a closed tube")]
ch.conserved({"CH4": 1, "O2": 2}, {"CO2": 1, "H2O": 2})
ch.conserved({"N2O4": 1}, {"NO2": 2})


def side(c, x, y, left, right, kind, colour):
    if left:
        c.label((x + 1.75, y), left, pos="left", gap=0)
        c.label((x + 2.95, y), right, pos="right", gap=0)
    else:
        two = molecules.mechanism("mechanisms/ozone-two-drawings.yaml")
        molecules._place(c, x + 0.2, y, lambda cc, p: molecules.state(cc, two, 1, p, bond=0.62, arrows=False))
        molecules._place(c, x + 3.05, y, lambda cc, p: molecules.state(cc, two, 2, p, bond=0.62, arrows=False))
    arrow(c, kind, (x + 1.93, y), 0.85, colour, 1.1)


@figure("f4-07-two-arrows-are-wrong", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five lines, each with a wrong arrow on the left and a better one on the right. Water to H+ and OH-: a plain arrow is "
            "wrong, the double half arrows are right. Ice to water at 0 degrees Celsius: the same. Methane and oxygen in a flame: "
            "the half arrows are wrong, a plain arrow is right. Two drawings of ozone: the half arrows are wrong, the two-headed "
            "arrow is right. N2O4 to 2 NO2 in a closed tube: the two-headed arrow is wrong, the half arrows are right.")
def two_arrows_are_wrong(c):
    page(c, FULL, H)
    ys = [7.6, 6.2, 4.8, 3.0, 1.0]
    for i, (y, (left, right, bad, good, where)) in enumerate(zip(ys, ROWS, strict=True)):
        c.label((0.2, y), str(i + 1), pos="center", color="muted")
        side(c, 0.35, y, left, right, bad, WRONG)
        side(c, 6.85, y, left, right, good, "accent")
        c.text((6.35, y - 0.55 if i != 3 else y - 0.85), where, color="muted", pos="center")
        cross(c, 6.05, y)
        hook(c, 12.75, y)
