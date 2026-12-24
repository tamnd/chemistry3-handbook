"""O2, Chapter 10, fig:dir-three-drawings. The three drawings of the ion of benzene with a newcomer E."""

from _o2 import page
from _o2_10 import POOR, arenium, say, same

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-10-arenium-three-drawings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three drawings of one ion with double-headed arrows between them. The carbon atom 1 at the top holds E and H. In the first drawing the plus is on carbon atom 2 with double bonds from 3 to 4 and from 5 to 6, in the second on 4, in the third on 6.")
def three(c):
    page(c, FULL, H)
    for k, x in enumerate((2.0, 6.7, 11.4)):
        r = arenium(c, x, 2.05, 1, k, b=0.85)
        for n in range(1, 7):
            spot = (2, 4, 6)[k]
            q = r[n] - 0.42 * r.unit(n)
            c.text(q, r"\textbf{" + str(n) + "}" if n == spot else str(n), color=POOR if n == spot else "muted")
        say(c, x, 0.3, f"plus on {(2, 4, 6)[k]}", POOR)
        if k:
            same(c, x - 2.35, 2.05, 0.8)
