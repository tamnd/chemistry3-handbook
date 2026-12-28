"""Q2, Chapter 13, fig:aga-e-and-g. Eight shapes of alanine in the study of 2023: energy at rest, with the smallest motion, and G at 298 K."""
import csv

from _q2_13 import BAD, FULL, HYBRID, INK, ROOT, figure, frame, lines, num, page

CM = 0.0119627
with open(ROOT / "data" / "Q2" / "alanine-shapes" / "extract" / "study.csv", newline="", encoding="utf-8") as h:
    STUDY = {r["shape"]: [CM * float(r[k]) for k in ("E_ChS_cm1", "H0_cm1", "G298_cm1")] for r in csv.DictReader(h) if r["G298_cm1"]}
LOW = {k: v for k, v in STUDY.items() if v[2] < 12}
assert [round(x, 1) for x in LOW["IIm"]] == [0.4, 2.1, 2.9] and list(LOW) == ["I", "IIm", "II", "IIIm", "I'", "I'm", "III'", "III'm"], LOW
COLOUR = {"I": HYBRID, "IIm": BAD}


@figure("q2-13-alanine-e-and-g", size=(FULL, 2.9), kind="graph",
        alt="Energies of eight shapes of alanine in kJ/mol above shape I in three columns: at rest, with the smallest motion, and G at 298 K. Shape I stays at 0 and is the lowest in all three. Shape IIa goes from 0.4 to 2.1 and to 2.9. Shape II goes from 1.2 to 3.3. The five others lie between 4.7 and 9.6 in all three columns.")
def chart(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 3), (-0.7, 10.2), (1.9, 0.95, 12.9, 6.9))
    f.axes("", "", xticks=(), yticks=(0, 2, 4, 6, 8, 10), over=0)
    for name, v in LOW.items():
        col = COLOUR.get(name, "muted")
        for k, y in enumerate(v):
            x = 0.15 + k
            c.segment(f(x, y), f(x + 0.55, y), color=col, width=2.2 if name in COLOUR else 1.2)
            if k < 2:
                c.segment(f(x + 0.55, y), f(x + 1, v[k + 1]), color=col, width=1.0 if name in COLOUR else 0.6, dash="dashed")
    for k, words in enumerate(("at rest, $E$", "with the smallest motion", "$G$ at 298 K")):
        lines(c, f(k + 0.42, 0)[0], 0.5, words, size="footnotesize")
    lines(c, f(2.75, 0)[0], f(0, LOW["I"][2])[1], "shape I", pos="right", color=HYBRID, size="footnotesize")
    lines(c, f(2.75, 0)[0], f(0, 2.65)[1], "IIa", pos="right", color=BAD, size="footnotesize")
    lines(c, f(2.75, 0)[0], f(0, 3.45)[1], "II", pos="right", color="muted", size="footnotesize")
    lines(c, 0.75, 6.3, "above", "shape I,", "kJ/mol", size="footnotesize")
    lines(c, f(0.42, 0)[0], f(0, 1.75)[1], num(LOW["II"][0], 1), color="muted", size="scriptsize")
    lines(c, f(0.42, 0)[0], f(0, 0.83)[1], num(LOW["IIm"][0], 1), color=BAD, size="scriptsize")
    assert INK
