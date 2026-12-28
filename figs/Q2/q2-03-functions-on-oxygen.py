"""Q2, Chapter 3, fig:bas-functions-on-oxygen. The functions of one oxygen atom on three rungs of the ladder of Dunning."""
from _q2_03 import FULL, HYBRID, INK, STRUT, card, figure, lobes, page, tint

RUNGS = (("cc-pVDZ", {"s": 3, "p": 2, "d": 1}), ("+ for cc-pVTZ", {"s": 1, "p": 1, "d": 1, "f": 1}), ("+ for cc-pVQZ", {"s": 1, "p": 1, "d": 1, "f": 1, "g": 1}))


@figure("q2-03-functions-on-oxygen", size=(FULL, 3.2), kind="orbital",
        alt="A grid with small clouds. The rows are the kinds s, p, d, f and g with 1, 3, 5, 7 and 9 functions. The first column has three s, two p and one d, 14 functions, cc-pVDZ. "
            "The second adds one each of s, p, d and f, 16 functions, for cc-pVTZ. The third adds one each of s, p, d, f and g, 25 functions, for cc-pVQZ.")
def grid(c):
    page(c, FULL, 3.2)
    x0, wide = (3.3, 7.2, 10.35), (3.7, 2.95, 2.95)
    total = 0
    for x, w, (name, kinds) in zip(x0, wide, RUNGS, strict=True):
        card(c, x, 0.95, x + w, 7.35, color=HYBRID, fill=tint(HYBRID, 0.95))
        c.text((x + w / 2, 7.75), STRUT + name, color=HYBRID)
        n = 0
        for i, k in enumerate("spdfg"):
            many = kinds.get(k, 0)
            for j in range(many):
                lobes(c, x + w / 2 + (j - (many - 1) / 2) * 1.15, 6.7 - 1.25 * i, k, 0.5)
            n += many * (2 * i + 1)
        total += n
        c.text((x + w / 2, 0.45), STRUT + (f"{n} functions" if name == "cc-pVDZ" else f"{n} more, {total}"))
    assert total == 55
    for i, k in enumerate("spdfg"):
        c.text((0.1, 6.7 - 1.25 * i), STRUT + f"kind {k}: {2 * i + 1}" + (" each" if i else ""), pos="right", gap=0, color=INK)
