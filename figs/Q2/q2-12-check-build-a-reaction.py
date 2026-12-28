"""Q2, Chapter 12, fig:err-build-check. Three reactions on paper to count the bonds."""
from _q2_12 import FULL, INK, STRUT, card, figure, lines, page


@figure("q2-12-check-build-a-reaction", size=(FULL, 2.1), kind="drawing",
        alt="Three cards. A: ethylene and methane give propane. B: propane and methane give two ethane. C: dimethyl ether and hydrogen give methanol and methane.")
def chart(c):
    page(c, FULL, 2.1)
    for i, (n, a, b) in enumerate((("A", r"$\mathrm{CH_2{=}CH_2 + CH_4}$", r"$\mathrm{CH_3CH_2CH_3}$"), ("B", r"$\mathrm{CH_3CH_2CH_3 + CH_4}$", r"$\mathrm{2\,CH_3CH_3}$"),
                                   ("C", r"$\mathrm{CH_3OCH_3 + H_2}$", r"$\mathrm{CH_3OH + CH_4}$"))):
        y = 3.75 - 1.75 * i
        card(c, 0.1, y - 0.15, 13.36, y + 1.4, color="muted")
        lines(c, 0.6, y + 0.62, n, color="muted")
        c.text((5.9, y + 0.62), a, pos="left", gap=0)
        c.arrow((6.3, y + 0.62), (7.4, y + 0.62), color="ink", width=1.4)
        c.text((7.8, y + 0.62), b, pos="right", gap=0)
