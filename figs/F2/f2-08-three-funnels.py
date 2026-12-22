"""F2, Chapter 8, fig:dis-three-funnels. 5.00 g in 100 mL of water, K = 3: 90 mL of solvent at once, or 30 mL three times."""

from _f2_08_funnel import OIL, WET, funnel

from chb.figlib import FULL, figure

K, W, M = 3, 100, 5.00


def rest(m, v):
    return m / (1 + K * v / W)


ONCE = rest(M, 90)
THRICE = [rest(M, 30)]
for _ in range(2):
    THRICE.append(rest(THRICE[-1], 30))
assert f"{ONCE:.2f}" == "1.35" and [f"{m:.2f}" for m in THRICE] == ["2.63", "1.39", "0.73"]


@figure("f2-08-three-funnels", size=(FULL, 2.8), panels=4, kind="apparatus",
        alt="Four separating funnels with 100 millilitres of water each. The first has 90 millilitres of solvent on top: 3.65 grams go up and 1.35 stay. The other three have 30 millilitres: "
            "2.37 grams go up and 2.63 stay, then 1.25 and 1.39, then 0.66 and 0.73.")
def four(*cs):
    rows = [(90, M, ONCE, "90 mL at once")] + [(30, m, r, f"30 mL, {n}") for m, r, n in zip([M, *THRICE], THRICE, ("first", "second", "third"), strict=False)]
    for c, (v, before, after, name) in zip(cs, rows, strict=True):
        c.view(-4.6, 9.6, -5.2, 15)
        c.caption = name
        s = funnel(c, (0, 0), [(W, WET), (v, OIL)])
        c.text((3.7, s.levels[1] - 0.6), f"{before - after:.2f} g", pos="right", color="series2")
        c.text((2.9, s.levels[0] - 3.2), f"{after:.2f} g", pos="right")
