"""P3, Chapter 4, fig:one-problem-three-engines. Three offers for engines between 500 K and 300 K."""

from _p3_04 import BIG, bath, machine, page

from chb.figlib import FULL, figure

H = 2.9
OFFERS = (("A", 1000, 350, 650), ("B", 1000, 420, 580), ("C", 1000, 300, 650))
BEST = 1 - 300 / 500
assert [q == w + out for _, q, w, out in OFFERS] == [True, True, False] and [w / q <= BEST for _, q, w, _ in OFFERS] == [True, False, True]


@figure("p3-04-problem-three-engines", size=(FULL, H), kind="drawing",
        alt="Three engines between a hot bath of 500 kelvin and a cold bath of 300 kelvin. A takes 1000 joules, gives 350 as work and 650 to the cold bath. B takes 1000, gives 420 and 580. C takes 1000, gives 300 and 650.")
def offers(c):
    page(c, FULL, H)
    bath(c, 0, BIG, 6.7, "hot bath, 500 K", True)
    bath(c, 0, BIG, 0.6, "cold bath, 300 K", False)
    for k, (name, q, w, out) in enumerate(OFFERS):
        x = 1.95 + 4.55 * k
        machine(c, x, 3.65, 6.39, 0.91, q, -out, -w, full=1000, r=0.55, words=name, broad=0.3, reach=1.3)
