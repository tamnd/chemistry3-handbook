"""O1, Chapter 3, fig:whe-ch-ladder. Ethyne, ethene and methane on the scale, with ammonia and water."""

from _o1_03 import page, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

SHOW = [("water", r"$\mathrm{H_2O}$", ""), ("ethyne", r"$\mathrm{HC{\equiv}CH}$", "half s"), ("ammonia", r"$\mathrm{NH_3}$", ""),
        ("ethene", r"$\mathrm{CH_2{=}CH_2}$", "a third s"), ("methane", r"$\mathrm{CH_4}$", "a quarter s")]
V = {n: PKA[n][0] for n, _, _ in SHOW}
assert V["ethyne"] < V["ammonia"] < V["ethene"] < V["methane"]


@figure("o1-03-ch-acids-ladder", size=(FULL, 1.75), kind="graph",
        alt="A pKa scale from 10 to 62. Water stands at 14 and ammonia at 35, in grey below the line. Ethyne stands at 25, ethene at 44 and methane at about 60, "
            "in colour above the line, with the words half s, a third s and a quarter s.")
def ladder(c):
    page(c, FULL, 1.75)
    def at(v):
        return 0.7 + (v - 10) * 0.23
    y = 2.0
    c.segment((at(10), y), (at(62), y), color="ink", width=1.0)
    for v in range(10, 61, 10):
        c.segment((at(v), y - 0.1), (at(v), y + 0.1), color="ink", width=0.8)
        words(c, at(v), y - 0.4, f"${v}$", "mutedtext")
    for n, f, share in SHOW:
        x, up = at(V[n]), bool(share)
        c.circle((x, y), 0.14, fill="accent" if up else "muted", color="white", width=0.6)
        value = "about 60" if n == "methane" else f"{V[n]:.2f}" if n == "water" else f"{V[n]:.0f}"
        if up:
            words(c, x, y + 1.95, f, "ink")
            words(c, x, y + 1.4, share, "accent")
            words(c, x, y + 0.6, value, "ink")
        else:
            words(c, x, y - 1.0, f, "mutedtext")
            words(c, x, y - 1.5, value, "mutedtext")
