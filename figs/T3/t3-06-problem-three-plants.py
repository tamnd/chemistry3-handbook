"""T3, Chapter 6, fig:nrj-problem-three-plants. Three accounts with a missing band, beside the number at the gate."""

from _t3 import page, says, words
from _t3_06 import bar
from chb.figlib import FULL, figure

P = (("A", 22.0, (("warm", 2.0, 2.15), ("stir", 0.4, 3.35), ("part", 14.0, 6.0), ("dry", None, 10.0))),
     ("B", 134.0, (("stir", 8.0, 2.15), ("part", None, 6.5), ("dry", 2.6, 10.65))),
     ("C", 35.0, (("warm", 3.0, 2.0), ("stir", None, 3.7), ("part", 21.0, 7.4), ("dry", 2.6, 10.65))))


@figure("t3-06-problem-three-plants", size=(FULL, 3.1), kind="drawing",
        alt="Three lying bars, each as long as the account of its plant. Plant A: warm 2.0, stir 0.4, part 14.0, dry with a "
            "question mark, gate 22.0. Plant B: stir 8.0, part with a question mark, dry 2.6, gate 134.0. Plant C: warm 3.0, stir "
            "with a question mark, part 21.0, dry 2.6, gate 35.0. The missing part is an empty broken box.")
def views(c):
    page(c, FULL, 3.1)
    for (name, gate, parts), y in zip(P, (6.0, 3.95, 1.9), strict=True):
        words(c, 0.3, y, "plant " + name, pos="right")
        per, x = gate / 9.0, 1.8
        lost = gate - sum(m for _, m, _ in parts if m is not None)
        for t, mj, at in parts:
            x1 = x + (lost if mj is None else mj) / per
            if mj is None:
                c.path([(x, y - 0.35), (x1, y - 0.35), (x1, y + 0.35), (x, y + 0.35)], color="ink", width=1.1, dash="dashed", closed=True)
            else:
                bar(c, x, y, mj, per, 0.7, "current" if t == "stir" else "heat")
            words(c, at, y + 0.72, f"{t} ?" if mj is None else f"{t} {mj}")
            x = x1
        words(c, 11.0, y, f"gate {gate}", pos="right")
    says(c, 13.2, 0.5, "invented accounts, MJ for 1 kg, each with its own scale")
