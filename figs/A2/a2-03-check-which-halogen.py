"""A2, Chapter 3, fig:twp-check-halogen. Four pairs of peaks, two units apart, for a question."""

from _a2_03 import FULL, STRUT, figure, group, mass, page


@figure("a2-03-check-which-halogen", size=(FULL, 2.05), aspect="auto", kind="spectrum",
        alt="Four pairs of bars. A at 64 and 66 with 100 to 32. B at 129 and 131 with nearly equal heights. C at 60 and 62 "
            "with 100 to 5. D at 27 and 29 with 85 to 100.")
def check_which_halogen(c):
    page(c, FULL, 2.05)
    for k, (letter, rec, a, b) in enumerate((("A", "CHLOROETHANE", 64, 66), ("B", "H_1211", 129, 131), ("C", "COS", 60, 62), ("D", "CHLOROETHANE", 27, 29))):
        x0 = 0.15 + 3.38 * k
        peaks = group(rec, a, b)
        most = max(h for _, h in peaks)
        mass(c, (x0, x0 + 2.95, 1.3, 4.35), [(m, 100 * h / most) for m, h in peaks], a - 2, b + 2, (a, b), width=6, mark=False)
        c.text((x0 + 0.25, 4.8), STRUT + r"\textbf{" + letter + "}", size="large")
