"""F5, Chapter 10: two rules that fail on the wheel with sixteen places."""

from _f5_10 import BAD, FINE, STRUT, page, rule, wheel

from chb.figlib import FULL, figure


@figure("f5-10-bad-wheel", size=(FULL, 3.0), kind="drawing",
        alt="Two wheels with sixteen places. Left, times 4 plus 3: every number goes to 3, 7, 11 or 15, and each of these goes to 15, where the path "
            "stays for ever. Right, times 3 plus nothing: from 7 the path goes to 5, 15, 13 and back to 7, and twelve places are never met.")
def bad(c):
    page(c, FULL, 3.0)
    for cx, a, plus, words, end in ((3.35, 4, 3, r"times 4, plus 3", "all end at 15"), (10.1, 3, 0, r"times 3, plus 0", "from 7: four places only")):
        at = wheel(c, cx, 3.95, 2.4, 16)
        if plus:
            for x in range(16):
                y = (a * x + plus) % 16
                assert (a * y + plus) % 16 == 15
                if x != y:
                    c.arrow(at(x, 0.38, y), at(y, 0.38, x), color=BAD if x % 4 == 3 else "muted", width=1.7 if x % 4 == 3 else 0.6)
            c.circle(at(15), 0.4, color=BAD, width=1.7)
        else:
            path, back = rule(7, a, plus, 16)
            assert path == [7, 5, 15, 13] and back == 7
            for x, y in zip(path, [*path[1:], back], strict=True):
                if (x - y) % 16 == 2:                              # a bow, past the number between the two
                    m = at((x + y) // 2, 0.95)
                    p, q = at(x, 0.4, (x + y) // 2 + 8), at(y, 0.4, (x + y) // 2 + 8)
                    bow = [tuple((1 - t) ** 2 * u + 2 * t * (1 - t) * v + t * t * w for u, v, w in zip(p, m, q, strict=True)) for t in (k / 20 for k in range(21))]
                    c.polyline(bow[:17], color=BAD, width=1.7)
                    c.arrow(bow[16], bow[20], color=BAD, width=1.7)
                else:
                    c.arrow(at(x, 0.38, y), at(y, 0.38, x), color=BAD, width=1.7)
        c.text((cx, 0.78), STRUT + words)
        c.text((cx, 0.3), STRUT + end, color=BAD, size=FINE)
