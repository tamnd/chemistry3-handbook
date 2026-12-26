"""P6, Chapter 7, fig:keq-flask. What a bulb of 1899 holds at 427 degrees."""

from _p6_07 import FULL, GREY, SMALL, STORE, page, random, two_atoms, words

from chb.figlib import figure

SPLIT = 0.2157
assert (round(100 * (1 - SPLIT)), round(50 * SPLIT)) == (78, 11)


@figure("p6-07-hydrogen-iodide-flask", size=(FULL, 3.0), kind="drawing",
        alt="A round bulb with 100 molecules: 78 of hydrogen iodide with a small and a large atom, 11 small pairs of hydrogen and 11 large pairs of "
            "iodine. Beside it the three counts.")
def f(c):
    page(c, FULL, 3.0)
    x0, y0, rad = 4.2, 3.55, 3.3
    c.circle((x0, y0), rad, color=STORE, width=2.2, fill="white")
    rnd, s = random.Random(3), 0.575
    net = [(x0 + s * (i + 0.5 * (j % 2)) + 0.1, y0 + s * 0.866 * j) for i in range(-7, 8) for j in range(-7, 8)]
    net = sorted(net, key=lambda p: (p[0] - x0) ** 2 + (p[1] - y0) ** 2)[:100]
    spots = sorted((x + rnd.uniform(-0.04, 0.04), y + rnd.uniform(-0.04, 0.04)) for x, y in net)
    for i, p in enumerate(spots):
        n = 0 if i % 9 == 4 and i // 9 < 11 else 1 if i % 9 == 8 and i // 9 < 11 else 2
        two_atoms(c, *p, *(("H", "H"), ("I", "I"), ("H", "I"))[n], turn=rnd.uniform(0, 180), r=(0.11, 0.13, 0.12)[n], show="none")
    kinds = [0 if i % 9 == 4 else 1 if i % 9 == 8 else 2 for i in range(100)]
    assert [kinds.count(k) for k in range(3)] == [11, 11, 78]
    for y, a, b, s in ((5.4, "H", "I", "78 HI"), (3.9, "H", "H", "11 H$_2$"), (2.4, "I", "I", "11 I$_2$")):
        two_atoms(c, 9.1, y, a, b, r=0.36)
        words(c, 10.0, y, s, pos="right")
    words(c, 8.7, 1.1, "427 °C, 100 molecules", pos="right", size=SMALL, color=GREY)
