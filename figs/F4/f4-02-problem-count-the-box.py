"""F4, Chapter 2, fig:sym-problem-boxes. Four boxes with particles: ammonia, a mixture of hydrogen and oxygen, neon, and a crystal."""

from _f4_signs import page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

W, S = 3.1, 3.42
BOXES = (({"NH3": 3}, 0.36, 3), ({"H2": 4, "O2": 2}, 0.4, 5), ({"Ne": 5}, 0.42, 2))


@figure("f4-02-problem-count-the-box", size=(FULL, 1.6), aspect="auto", kind="particles",
        alt="Four boxes. A: three molecules, each with one nitrogen and three hydrogens. B: four pairs of hydrogen atoms and two pairs of oxygen "
            "atoms. C: five single atoms of neon. D: rows of potassium and bromide ions that take turns, and the rows go on on all sides.")
def problem_count_the_box(c):
    page(c, FULL, 1.6)
    for k, name in enumerate("ABCD"):
        x = 0.05 + S * k
        m = x + (W / 2 if k < 3 else 1.42)
        c.text((m, 3.78), rf"\textbf{{{name}}}")
        if k < 3:
            what, r, seed = BOXES[k]
            ch.fill(c, ch.box(c, x, 0.1, x + W, 3.45), what, r=r, seed=seed, gap=0.08, show="symbol")
        else:
            n = {"K": 0, "Br": 0}
            for i in range(4):
                for j in range(4):
                    a = "K" if (i + j) % 2 else "Br"
                    n[a] += 1
                    el.atom(c, (m + 0.68 * (i - 1.5), 1.78 + 0.68 * (j - 1.5)), a, r=0.28 if a == "K" else 0.38,
                            charge=1 if a == "K" else -1, size="scriptsize")
            assert n == {"K": 8, "Br": 8}
            for u, v in ((-1, 0), (1, 0), (0, 1), (0, -1)):
                c.arrow((m + 1.42 * u, 1.78 + 1.42 * v), (m + 1.66 * u, 1.78 + 1.66 * v), color="muted", width=1.2)
