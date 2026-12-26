"""O2, Chapter 12, fig:amn-finder. Six molecules with all their nitrogen atoms marked. The moving figure tells what each pair does."""

from _o2_12 import PAIR, mark, mole, page, panel, words

from chb.figlib import FULL, figure

H = 3.3
CELLS = (("caffeine", 0.6, (2, 4, 9, 13)), ("histamine", 0.7, (1, 6, 8)), ("paracetamol", 0.6, (4,)), ("quinine", 0.46, (7, 17)), ("lidocaine", 0.52, (3, 9)), ("adenine", 0.68, (1, 3, 5, 7, 9)))


@figure("o2-12-amine-finder", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six cards with skeletal formulas: caffeine, histamine and paracetamol above, quinine, lidocaine and adenine below. Each nitrogen atom has a pale disc: four in caffeine, three in histamine, one in "
            "paracetamol, two in quinine, two in lidocaine and five in adenine.")
def finder(c):
    page(c, FULL, H)
    for k, (name, size, atoms) in enumerate(CELLS):
        x, y = 0.1 + 4.45 * (k % 3), 4.3 - 4.15 * (k // 3)
        panel(c, x, y, x + 4.32, y + 3.98, "muted", 0.98)
        d = mole(c, name, x + 2.16, y + 2.2, size, color="ink")
        for n in atoms:
            mark(c, d, n, PAIR, 0.23)
        words(c, x + 2.16, y + 0.3, name)
