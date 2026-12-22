"""P1, Chapter 7, fig:per-helium-where. Helium over neon or over beryllium: each place has a reason."""

from _p1_07 import BLOCK, boxes, tint

from chb.figlib import FULL, figure

FIRST = {"He": 24.6, "Ne": 21.6, "Ar": 15.8, "Be": 9.3, "Mg": 7.6}      # eV, NIST ASD


@figure("p1-07-helium-where", size=(FULL, 2.2), kind="drawing",
        alt="Left: helium above neon and argon. All three are gases of single atoms and hold their electrons firmly: 24.6, 21.6 and 15.8 eV. Right: "
            "helium above beryllium and magnesium. All three have two electrons in the last s box, but the prices are 24.6, 9.3 and "
            "7.6 eV.")
def helium(c):
    for x0, names, head in ((0, ("He", "Ne", "Ar"), "by behaviour"), (6.6, ("He", "Be", "Mg"), "by the last subshell")):
        c.text((x0 + 2.6, 0.75), head, pos="center")
        for i, s in enumerate(names):
            y, warm = -1.05 * i, s == "He"
            c.polygon([(x0, y - 0.5), (x0 + 1, y - 0.5), (x0 + 1, y + 0.45), (x0, y + 0.45)],
                      fill=tint(BLOCK["s"] if warm or x0 else BLOCK["p"], 0.75), width=0.8)
            c.label((x0 + 0.5, y), rf"\mathrm{{{s}}}", pos="center", size="normalsize")
            if x0 == 0:
                c.text((x0 + 1.25, y), f"{FIRST[s]:.1f} eV, a gas", pos="right")
            else:
                boxes(c, x0 + 1.3, y - 0.32, [2], "", u=0.6)
                c.text((x0 + 2.1, y), f"{i + 1}s,  {FIRST[s]:.1f} eV", pos="right")
    c.view(-0.2, 12.4, -2.8, 1.1)
