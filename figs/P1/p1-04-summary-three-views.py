"""P1, Chapter 4, fig:nuc-summary-three-views. Chlorine gas in three views: a jar, sixteen molecules of three kinds, and what
the mass spectrum says."""

from _p1_04 import CL, CL_MEAN, NEG, pattern

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

GAS = "#C9D94A"
SHARES = pattern([CL, CL])
COUNT = {k: round(16 * x) for k, x in SHARES.items()}
assert COUNT == {70: 9, 72: 6, 74: 1} and f"{CL_MEAN:.2f}" == "35.45"
ORDER = (70, 72, 70, 70, 72, 70, 72, 70, 70, 74, 70, 72, 72, 70, 70, 72)
assert {k: ORDER.count(k) for k in COUNT} == COUNT


@figure("p1-04-summary-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of chlorine. What you see: a closed jar with a pale yellow-green gas. What the particles do: sixteen "
            "molecules of two atoms, nine with two light atoms, six with one light and one heavy atom, one with two heavy "
            "atoms. What the symbols say: chlorine 35 and chlorine 37 with 17 protons, the mean mass 35.45 u, and a "
            "spectrum with lines at 70, 72 and 74.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.4)
    see.rounded_rect(2.1, 1.2, 7.9, 7.6, 0.7, color="ink", width=1.0, fill=tint(GAS, 0.45), layer=BACK)
    see.rounded_rect(2.9, 7.6, 7.1, 8.3, 0.1, color="ink", width=0.8, fill="grey")
    see.text((5, 4.4), "chlorine", pos="center")
    for k, kind in enumerate(ORDER):
        x, y = 1.35 + 2.45 * (k % 4), 2.0 + 2.15 * (k // 4)
        tilt = (0.42, 0.18) if k % 3 else (0.3, -0.34)
        for s, a in zip((-1, 1), {70: (35, 35), 72: (35, 37), 74: (37, 37)}[kind], strict=True):
            do.circle((x + s * tilt[0], y + s * tilt[1]), 0.5, color="ink", width=0.5, fill=NEG if a == 37 else tint(NEG, 0.72))
    symbols.label((5, 8.9), r"{}^{35}_{17}\mathrm{Cl}\qquad {}^{37}_{17}\mathrm{Cl}", pos="center")
    symbols.label((5, 7.2), r"\overline{m} = x_1 m_1 + x_2 m_2", pos="center")
    symbols.label((5, 6.0), r"\overline{m} = 35.45\ \mathrm{u}", pos="center")
    symbols.segment((1.0, 1.5), (9.0, 1.5), color="ink", width=0.7)
    for (a, x), px in zip(SHARES.items(), (2.4, 5.0, 7.6), strict=True):
        symbols.segment((px, 1.5), (px, 1.5 + 5.2 * x), color=NEG, width=2.6)
        symbols.text((px, 1.5), str(a), pos="below", gap=2)
