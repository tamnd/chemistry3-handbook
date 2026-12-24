"""O3, Chapter 1: check atoms at the pass."""

from _o3_01 import GREY, frame, math, np, page, words

from chb.figlib import FULL, figure


@figure("o3-01-check-atoms-at-the-pass", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three frames, each with a rate law and a hill with an empty dashed ring on its top. First, k times A times B. Second, "
            "k times A squared. Third, k times A divided by X.")
def check_atoms_at_the_pass(c):
    page(c, FULL, 1.75)
    laws = ("$k\\,[\\mathrm{A}][\\mathrm{B}]$", "$k\\,[\\mathrm{A}]^{2}$", "$k\\,[\\mathrm{A}]/[\\mathrm{X}]$")
    for k, t in enumerate(laws):
        x0 = 0.12 + 4.52 * k
        frame(c, x0, 0.15, x0 + 4.32, 4.3, k=0.97)
        words(c, x0 + 0.45, 3.8, str(k + 1), "mutedtext")
        words(c, x0 + 2.16, 3.8, t)
        x = np.linspace(x0 + 0.25, x0 + 4.07, 80)
        c.path([(u, 0.45 + 0.95 * math.exp(-((u - x0 - 2.16) / 0.75) ** 2)) for u in x], color="ink", width=1.3)
        c.circle((x0 + 2.16, 2.4), 0.9, color=GREY, width=1.1, dash="dashed", fill="white")
