"""S14, Chapter 8, fig:met-pool-and-salt. The same slide by one place in a metal and in a salt."""

from _s14_08 import FILL, NOTE, POOL, PUSH, STRUT, core, electron, ion, page, ring, spread

from chb.figlib import FULL, figure

D = 0.62


@figure("s14-08-pool-and-salt", size=(FULL, 1.9), kind="crystal",
        alt="Four drawings with four rows of particles. In the metal the two upper rows move by one place, and each core still has a core and electrons under it. In the salt "
            "they move by one place too, plus stands over plus and minus over minus, and arrows push the halves apart.")
def pool_and_salt(c):
    page(c, FULL, 1.9)
    for k, words in enumerate(("metal, before", "metal, after", "salt, before", "salt, after")):
        metal, after = k < 2, k % 2
        x0, y0 = (0.45, 3.35, 7.35, 10.2)[k], 1.3
        side, lift = D * after, 0.42 if k == 3 else 0.0
        at = {(i, j): (x0 + D * j + (side if i > 1 else 0), y0 + D * i + (lift if i > 1 else 0)) for i in range(4) for j in range(4)}
        if metal:
            for i, s in ((0, 0.0), (2, side)):
                c.path([(x0 - 0.34 + s, y0 + D * i - 0.34), (x0 + 3 * D + 0.34 + s, y0 + D * i - 0.34), (x0 + 3 * D + 0.34 + s, y0 + D * (i + 1) + 0.34),
                        (x0 - 0.34 + s, y0 + D * (i + 1) + 0.34)], closed=True, fill=POOL, color=None, layer=FILL)
                box = (x0 - 0.3 + s, y0 + D * i - 0.3, x0 + 3 * D + 0.3 + s, y0 + D * (i + 1) + 0.3)
                for p in spread(8, box, [q for (r, _), q in at.items() if r in (i, i + 1)], 0.2, 0.07, seed=21 + i, gap=0.08):
                    electron(c, *p, 0.07)
        for (i, j), p in at.items():
            if metal:
                core(c, p, r=0.2)
            else:
                plus = (i + j) % 2 == 0
                ion(c, *p, plus, 0.21 if plus else 0.285)
        ring(c, at[2, 1], 0.27 if metal else 0.34, NOTE)
        if k == 3:
            for j in range(1, 4):
                x, m = x0 + D * j, y0 + 1.5 * D + lift / 2
                for s in (-1, 1):
                    c.arrow((x + 0.31, m + 0.05 * s), (x + 0.31, m + 0.42 * s), color=PUSH, width=1.4)
        c.text((x0 + 1.5 * D + side / 2, 0.4), STRUT + words)
