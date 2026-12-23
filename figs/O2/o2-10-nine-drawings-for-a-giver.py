"""O2, Chapter 10, fig:dir-giver. Anisole and a newcomer E: four drawings at ortho and para, three at meta."""

from _o2 import page
from _o2_10 import CENTRE, POOR, arenium, ion, pair, panel, plus, same, say, tint

from chb.figlib import FULL, figure

H = 3.55
B = 0.55


@figure("o2-10-nine-drawings-for-a-giver", size=(FULL, H), aspect="auto", kind="structure",
        alt="Drawings of anisole with a newcomer E in three rows. Row ortho: three drawings with the plus on carbon, and a fourth with a double bond between the ring and oxygen and the plus on oxygen, framed. Row meta: only three drawings. Row para: again a fourth one with the plus on oxygen.")
def giver(c):
    page(c, FULL, H)
    for i, (name, place) in enumerate((("ortho", 2), ("meta", 3), ("para", 4))):
        y = 7.35 - 3.0 * i
        say(c, 0.05, y, r"\textit{" + name + "}", pos="right")
        order = [0, 1, 2] if name == "meta" else sorted(range(3), key=lambda k, p=place: ion(p)[k][0] == 1) + [3]
        for n, k in enumerate(order):
            x = 2.45 + 3.05 * n
            if k == 3:
                panel(c, x - 1.05, y - 1.38, x + 1.65, y + 1.4, CENTRE, tint(CENTRE, 0.92), 1.2)
            r = arenium(c, x, y - 0.12, place, k, "OCH3", B, colour=None, four=True)
            pair(c, r.head, 180)
            if k == 3:
                plus(c, r.head + (-0.02, 0.32), POOR)
            else:
                pair(c, r.head, 90)
            if n:
                same(c, x - 1.5, y - 0.12, 0.4)
        if name == "meta":
            say(c, 11.75, y - 0.12, "no fourth one", "muted")
