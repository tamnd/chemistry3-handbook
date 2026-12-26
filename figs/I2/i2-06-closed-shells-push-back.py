"""I2, Chapter 6, fig:spn-closed-shells. One mole of a nickel salt: what is measured, what the closed shells take away, what is left for the single electrons."""

from _i2_06 import GREY, HUE, MAGNETS, TWIN, WRONG, page, say, tint
from chb.figlib import FULL, figure


@figure("i2-06-closed-shells-push-back", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Three bars for one mole of ammonium nickel sulfate at 287 K, in millionths of a cubic centimetre per mole. The two single electrons pull with 4413. The closed shells push with 195. The balance shows the difference, 4218.")
def closed_shells_push_back(c):
    page(c, FULL, 1.75)
    mass, _, closed, rows = MAGNETS[TWIN["Ni"]]
    seen = rows[-1][1] * mass
    x = lambda v: 4.9 + v * 1.45e-3
    for y, a, b, hue, words, number in ((3.55, 0, seen - closed, HUE["Ni"], "two single electrons: pull", f"{seen - closed:.0f}"), (2.3, seen, seen - closed, WRONG, "closed shells: push", f"−{-closed}"),
                                        (1.05, 0, seen, GREY, "the balance shows", f"{seen:.0f}")):
        c.polygon([(x(a), y - 0.32), (x(b), y - 0.32), (x(b), y + 0.32), (x(a), y + 0.32)], fill=tint(hue, 0.55), color=hue, width=1.1)
        say(c, 4.65, y, words, pos="left")
        say(c, x(max(a, b)) + 0.2, y, number, pos="right", hue=hue, bold=True)
    for v in (seen, seen - closed):
        c.segment((x(v), 0.73 if v == seen else 1.98), (x(v), 2.62 if v == seen else 3.87), color="muted", width=0.7, dash="dashed")
    c.segment((x(0), 0.6), (x(0), 4.0), width=1.2)
    c.label((x(0), 0.25), r"\mathrm{in}\ 10^{-6}\ \mathrm{cm^3/mol,\ at\ 287\ K}", pos="right", gap=0, color="muted")
