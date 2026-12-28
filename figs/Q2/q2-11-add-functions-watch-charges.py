"""Q2, Chapter 11, fig:chg-watch. The charges of methanol by Mulliken's rule in three sets, on one unchanged molecule."""

from _q2_11 import FULL, HIGH, LOW, SETS, SET_NAME, SMALL, atoms, charges, dipole, look, np, page, sticks, true_minus, words

from chb.figlib import figure


@figure("q2-11-add-functions-watch-charges", size=(FULL, 2.1), kind="structure",
        alt="Four times the same molecule methanol, one for each set. The arrow of the dipole moment hardly changes. The numbers at carbon and oxygen differ from picture to picture.")
def fig(c):
    page(c, FULL, 2.1)
    frame = look(0, 12)
    middle = np.array([0.7, 0, 0])
    a = atoms("methanol")
    for i, b in enumerate(SETS):
        x = 1.75 + 3.37 * i
        sticks(c, "methanol", (x, 3.1), 0.78, frame, middle, r=0.2, width=1.8)
        q = charges("methanol", "Mulliken", b)
        for (s, _), v in zip(a, q):
            if s != "H":
                words(c, x + (0.72 if s == "O" else -0.72), 1.45, f"{s} {true_minus(v, plus=True)}", color=LOW if v < 0 else HIGH)
        words(c, x, 0.9, SET_NAME[b])
        words(c, x, 0.4, f"{dipole('methanol', b):.2f} D", size=SMALL)
    words(c, 0.1, 5.0, "charges of carbon and oxygen, rule of Mulliken, $e$", pos="right", gap=0)
