"""Q2, Chapter 7, fig:cnf-tree. Three choices at each bond: 3, 9, 27, 81, 243 ends. No data file: counted here."""
from _q2_07 import FIELD, FULL, GREY, INK, figure, page, words


@figure("q2-07-tree-of-choices", size=(FULL, 3.25), aspect="auto", kind="drawing",
        alt="A tree that grows to the right. From one point three branches go out, named plus, a and minus. Each end branches into three again, five times. Under the tree stand the numbers of ends: 3, 9, 27, 81 and 243, with the names butane, pentane, hexane, heptane and octane. One path, a a a a a, is drawn thick.")
def tree(c):
    page(c, FULL, 3.25)
    xs, mid, high = (0.7, 3.1, 5.5, 7.9, 10.3, 12.7), 4.65, 6.2
    ends = [mid]
    for n in range(5):
        gap, new = high / 3 ** (n + 1), []
        for y in ends:
            for k in (1, 0, -1):
                q = y + k * gap
                thick = k == 0 and abs(y - mid) < 1e-9
                c.segment((xs[n], y), (xs[n + 1], q), color=FIELD if thick else GREY, width=2.0 if thick else (0.9, 0.8, 0.6, 0.45, 0.3)[n])
                new.append(q)
        ends = new
    assert len(ends) == 243
    for k, w in ((1, "+"), (0, "a"), (-1, "−")):
        words(c, 1.9, mid + 0.5 * k * high / 3 + 0.27, w, color=FIELD if k == 0 else INK)
    for n, name in enumerate(("butane", "pentane", "hexane", "heptane", "octane")):
        x = min(xs[n + 1], 12.55)
        words(c, x, 0.95, str(3 ** (n + 1)))
        words(c, x, 0.45, name)
        words(c, (xs[n] + xs[n + 1]) / 2, 8.0, f"bond {n + 1}", color=GREY)
    words(c, 0.75, 0.95, "ends")
