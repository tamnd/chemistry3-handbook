"""M1, Chapter 5, fig:flr-one-gram-by-length. One gram in ten equal parts, sorted by length, with the share of the chains in each."""

from _m1_05 import ONE, TWO, num, page, share, tint, words

from chb.figlib import FULL, figure


@figure("m1-05-one-gram-by-length", size=(FULL, 2.7), kind="drawing",
        alt="A bar cut into ten equal parts of 0.1 gram, sorted from the shortest chains on the left to the longest on the right. The parts end at 26, 41, 54, 68, 83, 100, 121, 148 and 193 units. Below each part a bar shows its share of all chains: 41, 16, 10, 8, 7, 5, 5, 4, 3 and 2 percent.")
def gram(c):
    page(c, FULL, 2.7)
    p, ends, shares, mass, n, x = 0.98, [], [], 0.0, 0.0, 0
    while len(ends) < 9:
        x += 1
        mass += share(p, x)
        n += num(p, x)
        if mass >= (len(ends) + 1) / 10:
            ends.append(x)
            shares.append(n)
            n = 0.0
    shares.append(1 - sum(shares))
    assert ends == [26, 41, 54, 68, 83, 100, 121, 148, 193]
    x0, step, y = 0.6, 1.2, 4.6
    words(c, x0, 6.4, "one gram, the shortest chains first; the numbers are lengths in units", pos="right")
    for k in range(10):
        a = x0 + k * step
        c.polygon([(a, y), (a + step, y), (a + step, y + 0.8), (a, y + 0.8)], fill=tint(TWO, 0.85 - 0.08 * k), color="ink", width=0.9)
        if k < 9:
            words(c, a + step, y + 1.12, str(ends[k]))
        h = 3.0 * shares[k] / shares[0]
        c.polygon([(a + 0.3, y - 0.45), (a + 0.9, y - 0.45), (a + 0.9, y - 0.45 - h), (a + 0.3, y - 0.45 - h)], fill=ONE, color=None)
        words(c, a + 0.6, y - 0.72 - h, rf"{100 * shares[k]:.0f} \%")
    words(c, 12.6, 1.1, "share of all chains", colour=ONE, pos="left")
