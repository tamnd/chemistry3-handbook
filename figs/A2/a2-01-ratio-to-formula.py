"""A2, Chapter 1, fig:clu-ratio. One ratio and three formulas, with the masses that part them."""

from _a2 import CARBON, GREY, MASS, OUT, cross, hook, page, tint
from _a2_01 import words

from chb.figlib import FULL, figure

H = 2.25
AW = {"C": 12.011, "H": 1.008, "O": 15.999}
MASSES = [n * (3 * AW["C"] + 6 * AW["H"] + AW["O"]) for n in (1, 2, 3)]
assert [round(m) for m in MASSES] == [58, 116, 174]


@figure("a2-01-ratio-to-formula", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three groups of balls. One portion: three carbon, six hydrogen and one oxygen atom, C3H6O, 58. Two portions, C6H12O2, 116. Three portions, C9H18O3, 174. All three "
            "have 62.04 percent carbon. A hook stands at 58 and a cross at the other two.")
def ratio(c):
    page(c, FULL, H)
    for k, (x, w, f) in enumerate(((1.5, 2.6, "C$_3$H$_6$O"), (5.45, 4.4, "C$_6$H$_{12}$O$_2$"), (10.55, 5.4, "C$_9$H$_{18}$O$_3$"))):
        n = k + 1
        words(c, x, 5.35, f)
        c.rounded_rect(x - w / 2, 2.75, x + w / 2, 4.95, 0.12, color=GREY, width=0.8, fill="white")
        for j in range(n):
            cx = x + 1.7 * (j - (n - 1) / 2)
            if j:
                c.segment((cx - 0.85, 2.95), (cx - 0.85, 4.75), color="muted", width=0.6, dash="dotted")
            for i in range(3):
                c.circle((cx - 0.48 + 0.48 * i, 4.55), 0.2, color="ink", width=0.6, fill="#374151")
                for v in (0, 1):
                    c.circle((cx - 0.48 + 0.48 * i, 3.98 - 0.36 * v), 0.13, color="ink", width=0.7, fill="white")
            c.circle((cx, 3.08), 0.19, color="ink", width=0.6, fill="#C30503")
        words(c, x, 2.35, r"62.04 \% C", CARBON)
        ok = n == 1
        ink = MASS if ok else OUT
        c.rounded_rect(x - 1.15, 0.95, x + 1.15, 1.75, 0.1, color=ink, width=1.3 if ok else 0.8, fill=tint(ink, 0.88))
        words(c, x - 0.25, 1.35, f"mass {round(MASSES[k])}", ink if ok else "mutedtext")
        (hook if ok else cross)(c, x + 0.8, 1.35, 0.17)
    words(c, 6.7, 0.35, "The mass spectrometer finds 58 for one molecule.", "mutedtext")
