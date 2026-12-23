"""S14, Chapter 5, fig:une-share-of-a-charge. The share of a whole charge that has moved in six molecules of a gas."""

from _s14_05 import DIPOLE, MARK, ph, share, words
from chb.figlib import WIDE, figure, tint

# lengths in pm: refs/nistgeometry2022 and refs/linstrom2026; the 9.00 D of NaCl are in the text of refs/nelson1967
SIX = [("Cl_2", 0.0, 198.8), ("HI", DIPOLE["HI"], 160.9), ("HBr", DIPOLE["HBr"], 141.4), ("HCl", DIPOLE["HCl"], 127.5), ("HF", DIPOLE["HF"], 91.7),
       ("NaCl", DIPOLE.get("NaCl", 9.00), 236.1)]
PERCENT = [round(100 * share(d, pm)) for _, d, pm in SIX]
assert PERCENT == [0, 6, 12, 18, 41, 79], PERCENT


@figure("s14-05-share-of-a-charge", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph with six bars from 0 to 100 percent. Chlorine has 0, hydrogen iodide 6, hydrogen bromide 12, hydrogen chloride 18, hydrogen fluoride "
            "41 and sodium chloride 79. There is no step from zero to 100.")
def bars(c):
    f = ph.Frame(c, (0, 6), (0, 100), box=(0, 0, 9.0, 4.7))
    f.axes("", "", xticks=(), yticks=range(0, 101, 25))
    for k, ((name, _, _), p) in enumerate(zip(SIX, PERCENT, strict=True)):
        a, b = f(k + 0.22, 0), f(k + 0.78, p)
        if p:
            c.path([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], closed=True, fill=tint(MARK, 0.55), color=MARK, width=0.8)
        c.label(f(k + 0.5, p), str(p), pos="above", size="footnotesize")
        c.label(f(k + 0.5, 0), rf"\mathrm{{{name}}}", pos="below", gap=4)
    words(c, (0.15, 5.05), "share of a whole charge, in percent", size="footnotesize", pos="right")
