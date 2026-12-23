"""E1, Chapter 12, fig:pil-bursts. Water creeps into a tablet, some grains swell, and the tablet falls to pieces."""

from _e1 import page
from _e1_12 import WATER, block, grain, grains, hashed, in_lens, moved, tint, words

from chb.figlib import BACK, FULL, figure


@figure("e1-12-how-a-tablet-bursts", size=(FULL, 2.1), kind="particles",
        alt="Three pictures of a tablet cut through, under water. First the grains lie close together. Then the blue-grey grains with a bar have grown, water stands in "
            "wide gaps and the tablet has cracks. Last the grains lie apart as a heap on the ground.")
def bursts(c):
    page(c, FULL, 2.1)
    got = None
    for k, x in enumerate((0.1, 4.56, 9.02)):
        block(c, x, 0.75, x + 4.3, 5.25, color="light", width=0.7, fill=tint(WATER, 0.86), layer=BACK)
        words(c, x + 2.15, 0.35, ("water creeps in", "some grains swell", "it falls to pieces")[k])
        m = (x + 2.15, 2.75)
        got = grains(in_lens(m, 3.5, 2.5, rim=0.0), (x + 0.3, 1.45, x + 4.1, 4.2), 0.37, seed=5, shrink=0.96)
        kinds = ["active" if hashed(n, 21) < 0.25 else "swell" if hashed(n, 21) < 0.42 else "helper" for _, _, n in got]
        if k == 0:
            for (_, ring, _), kind in zip(got, kinds, strict=True):
                grain(c, ring, kind)
            for a, b in (((x + 0.12, 4.75), (x + 0.75, 3.85)), ((x + 2.15, 4.95), (x + 2.15, 4.1)), ((x + 4.18, 4.75), (x + 3.55, 3.85)),
                         ((x + 0.35, 0.95), (x + 0.85, 1.6)), ((x + 3.95, 0.95), (x + 3.45, 1.6))):
                c.arrow(a, b, color=WATER, width=1.3)
        elif k == 1:
            for (p, ring, n), kind in zip(got, kinds, strict=True):
                big = 1.24 if kind == "swell" else 0.94
                s = 0.17 + (0.09 if p[1] > 2.75 + 0.8 * (p[0] - m[0]) else 0)
                grain(c, moved(ring, s * (p[0] - m[0]), s * (p[1] - m[1]), big), kind)
        else:
            order = sorted(range(len(got)), key=lambda i: got[i][0][1])
            i = 0
            for row, count in enumerate((11, 10, 9, 8, 7, 6, 5, 4, 3, 2)):                    # the heap on the ground
                for q in range(count):
                    if i == len(order):
                        break
                    p, ring, n = got[order[i]]
                    tx = x + 2.15 + 0.375 * (q - (count - 1) / 2) + 0.06 * (hashed(n, 8) - 0.5)
                    ty = 0.97 + 0.335 * row + 0.05 * hashed(n, 9)
                    grain(c, moved(ring, tx - p[0], ty - p[1], 1.0 if kinds[order[i]] == "swell" else 0.88), kinds[order[i]])
                    i += 1
