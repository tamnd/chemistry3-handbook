"""O1, Chapter 3, fig:whe-four-holders. The atom, the sharing, the pull and the orbital, with one pair of acids each."""

from _o1_03 import RICH, RIGHT, page, pka, sign, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL
from _o1_numbers import PKA

COLOURS = "real"
P = lambda n: PKA[n][0]
ROWS = [("1  atom", "which atom?", (r"$\mathrm{CH_3CH_2OH}$", pka("ethanol")), (r"$\mathrm{CH_3CH_2SH}$", pka("ethanethiol")), "S instead of O"),
        ("2  sharing", "a second home?", (r"$\mathrm{CH_3CH_2OH}$", pka("ethanol")), (r"$\mathrm{CH_3COOH}$", pka("ethanoic acid")), "a second oxygen"),
        ("3  pull", "a greedy neighbour?", (r"$\mathrm{CH_3COOH}$", pka("ethanoic acid")), (r"$\mathrm{CCl_3COOH}$", pka("trichloroethanoic acid")), "three chlorines"),
        ("4  orbital", "how much s?", (r"$\mathrm{CH_2{=}CH_2}$", P("ethene")), (r"$\mathrm{HC{\equiv}CH}$", P("ethyne")), "half s, not a third")]
assert all(a[1] > b[1] for _, _, a, b, _ in ROWS)


@figure("o1-03-four-holders", size=(FULL, 2.7), kind="drawing",
        alt="A table with four rows. Atom: ethanol 15.9 and ethanethiol 10.6. Sharing: ethanol 15.9 and ethanoic acid 4.8. Pull: ethanoic acid 4.8 and "
            "trichloroethanoic acid 0.5. Orbital: ethene 44 and ethyne 25.")
def holders(c):
    page(c, FULL, 2.7)
    words(c, 5.9, 6.4, r"weaker acid, $\mathrm{p}K_\mathrm{a}$", "mutedtext")
    words(c, 9.35, 6.4, r"stronger acid, $\mathrm{p}K_\mathrm{a}$", "mutedtext")
    for k, (name, ask, a, b, why) in enumerate(ROWS):
        y = 5.2 - 1.45 * k
        c.polygon([(0.1, y - 0.6), (3.95, y - 0.6), (3.95, y + 0.6), (0.1, y + 0.6)], fill=tint(RIGHT, 0.88), color=None, layer=FILL)
        words(c, 0.3, y + 0.23, name, RIGHT, "right")
        words(c, 0.62, y - 0.25, ask, "ink", "right")
        for x, (f, v), col in ((5.9, a, "mutedtext"), (9.35, b, "ink")):
            words(c, x, y + 0.23, f, col)
            words(c, x, y - 0.27, f"${v:.0f}$" if v > 20 else f"${v:.1f}$", col)
        c.path([(7.25, y), (7.95, y)], color="ink", width=0.8, arrow="->")
        words(c, 10.75, y, why, "ink", "right")
