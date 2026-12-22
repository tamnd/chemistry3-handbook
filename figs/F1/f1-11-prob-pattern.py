"""F1, Chapter 11, fig:cha-prob-pattern. The lines of three substances with two halogen atoms each."""

from _f1_11 import BR81, HEAVY

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

CL37 = 0.242                                                 # P1, Section 4.5 (ciaaw2026)
WANT = {"a": (100, 64, 10), "b": (51, 100, 49), "c": (77, 100, 24)}


def pattern(p, q):
    """The lines M, M+2 and M+4 of two places with the shares p and q of the heavy atom, the highest one as 100."""
    out = ((1 - p) * (1 - q), p * (1 - q) + q * (1 - p), p * q)
    return tuple(100 * x / max(out) for x in out)


SETS = {"a": pattern(CL37, CL37), "b": pattern(BR81, BR81), "c": pattern(BR81, CL37)}


@figure("f1-11-prob-pattern", size=(FULL, 2.1), aspect="auto", panels=3, share=False, kind="spectrum",
        alt="Three sets of lines at M, M+2 and M+4. The heights are 100, 64 and 10 in (a), 51, 100 and 49 in (b), and 77, 100 and 24 in (c).")
def prob_pattern(*panels):
    for c, (name, got) in zip(panels, SETS.items(), strict=True):
        assert tuple(round(x) for x in got) == WANT[name]
        c.caption = ""
        pl.plot_frame(c, -0.7, 2.7, 0, 122, x="", y="", xticks=(0, 1, 2), xticklabels=(r"\text{M}", r"\text{M+2}", r"\text{M+4}"), yticks=(), grid=False)
        for i, x in enumerate(got):
            c.segment((i, 0), (i, x), color=HEAVY, width=2.6)
            c.text((i, x), f"{x:.0f}", pos="above", gap=3, size="footnotesize")
