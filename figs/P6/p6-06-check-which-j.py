"""P6, Chapter 6, fig:oph-check-j. Check question: three molecules that want to turn."""

from _p6_06 import EVEN, FULL, MANY, MARK, STORE, h2, page, rect, spin_arrow, tint, words

from chb.figlib import figure


@figure("p6-06-check-which-j", size=(FULL, 2.1), kind="drawing",
        alt="Three cards. Hydrogen with opposed spins and the question J = 3. Hydrogen with opposed spins and the question J = 4. HD, one "
            "small and one large nucleus, and the question J = 3.")
def f(c):
    page(c, FULL, 2.1)
    for i, (name, j) in enumerate(((r"$\mathrm{H_2}$, spins opposed", 3), (r"$\mathrm{H_2}$, spins opposed", 4), ("HD", 3))):
        x = 2.2 + 4.5 * i
        rect(c, x - 2.0, 0.3, x + 2.0, 4.95, color=STORE, fill=STORE, k=0.95, width=0.8)
        words(c, x, 4.45, name)
        if i < 2:
            h2(c, x, 2.75, False, turn=15, r=0.38)
        else:
            c.circle((x - 0.32, 2.67), 0.32, color=EVEN, fill="white", width=1.0, layer=MARK)
            c.circle((x + 0.36, 2.83), 0.44, color=STORE, fill=tint(STORE, 0.75), width=1.0, layer=MARK)
            words(c, x - 0.32, 2.67, "H")
            words(c, x + 0.36, 2.83, "D")
        for a in (50, 230):
            spin_arrow(c, x, 2.75, 1.12, a, a + 75, color=MANY, width=1.4)
        words(c, x, 0.85, f"$J={j}$ ?", color=MANY)
