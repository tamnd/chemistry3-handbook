"""P1, Chapter 8, fig:pul-summary-three-views. Light takes the outer electron of sodium and of potassium, in three views."""

from _p1_08 import CLOUD, FIRST, KJ, LEFT, PULL, cloud, electron, nucleus, road

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

HC = 1239.84198                                       # eV nm, from the exact h, c and e of CODATA 2022
LONGEST = {s: HC / FIRST[s] for s in ("Na", "K")}      # nm: the longest wavelength that takes the electron out
assert {s: round(w) for s, w in LONGEST.items()} == {"Na": 241, "K": 286}
assert [round(FIRST[s] * KJ) for s in ("Na", "K")] == [496, 419]
assert [f"{road(s):.2f}" for s in ("Na", "K")] == ["1.84", "2.26"]


@figure("p1-08-summary-three-views", size=(FULL, 2.9), panels=3, kind="three-views",
        alt="Light takes an electron from sodium and from potassium, in three views. What you see: with the vapour of sodium a "
            "current begins when the light is shorter than 241 nanometres, with potassium already at 286. What the particles "
            "do: the outer electron leaves the third shell of sodium, and the fourth shell of the larger potassium atom. What "
            "the symbols say: 496 and 419 kilojoules per mole, with 1.84 protons left for n equal 3 and 2.26 for n equal 4.")
def summary(see, do, symbols):
    ch.three_views(see, do, symbols, height=11.4)
    rows = ((8.3, "Na", 11, (0.95, 1.55)), (2.7, "K", 19, (0.75, 1.25, 1.75)))
    for y, s, z, radii in rows:
        x = {w: 0.9 + 8.2 * (w - 200) / 120 for w in (200, 240, 280, 320, LONGEST[s])}
        see.polygon([(x[200], y - 0.6), (x[LONGEST[s]], y - 0.6), (x[LONGEST[s]], y + 0.7), (x[200], y + 0.7)], fill=tint(LEFT, 0.55),
                    color="none", width=0)
        see.segment((x[200], y - 0.6), (x[320], y - 0.6), color="ink", width=0.8)
        see.segment((x[LONGEST[s]], y - 0.6), (x[LONGEST[s]], y + 1.0), color=LEFT, width=1.4)
        see.text((x[LONGEST[s]], y + 1.0), f"{LONGEST[s]:.0f} nm", pos="above", gap=2, color=LEFT)
        see.text(((x[200] + x[LONGEST[s]]) / 2, y + 0.05), "current", pos="center", size="footnotesize")
        see.text(((x[320] + x[LONGEST[s]]) / 2, y + 0.05), "none", pos="center", size="footnotesize", color="muted")
        for w in (200, 240, 280, 320):
            see.segment((x[w], y - 0.6), (x[w], y - 0.75), color="ink", width=0.6)
            see.text((x[w], y - 0.75), f"{w}", pos="below", gap=2, size="scriptsize")
        cx = 3.9
        for i, r in enumerate(reversed(radii)):
            cloud(do, cx, y, r, k=0.82 - 0.13 * i)
        nucleus(do, cx, y, z, r=0.5)
        r = radii[-1] + (0.45 if s == "Na" else 0.6)
        do.circle((cx, y), r, color=CLOUD, width=0.7)
        electron(do, cx + r, y, r=0.2)
        do.arrow((cx + r + 0.35, y), (9.3, y), color=PULL, width=1.1)
        for dy, text in ((1.25, rf"\mathrm{{{s}(g) \to {s}^+(g) + e^-}}"), (0.0, rf"E_\mathrm{{i}} = {FIRST[s] * KJ:.0f}\ \mathrm{{kJ/mol}}"),
                         (-1.25, rf"n = {3 if s == 'Na' else 4},\ Z_\mathrm{{eff}} \approx {road(s):.2f}")):
            symbols.label((5, y + dy), text, pos="center", size="footnotesize")
    symbols.segment((1.2, 5.5), (8.8, 5.5), color="muted", width=0.5)
