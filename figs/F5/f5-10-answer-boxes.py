"""F5, Chapter 10, for an answer: how many of thirty boxes are empty."""

import math

from _f5_10 import CHOSEN, FINE, LOST, Frame, page, says

from chb.figlib import FULL, figure


@figure("f5-10-answer-boxes", size=(FULL, 2.4), kind="graph",
        alt="Bars for the chance of 5 to 16 empty boxes in percent: 0.1, 0.4, 1.8, 5.9, 13.2, 20.6, 23.1, 18.4, 10.6, 4.3, 1.3 and 0.3. The bars from 9 to 13 are blue. The bar for 11, the "
            "number in the problem, has the mark of an arrow.")
def empty(c):
    page(c, FULL, 2.4)
    chance = [1.0] + [0.0] * 30
    for _ in range(30):
        chance = [chance[k] * k / 30 + (chance[k - 1] * (31 - k) / 30 if k else 0) for k in range(31)]
    share = {30 - k: 100 * p for k, p in enumerate(chance)}
    shown = [round(share[n], 1) for n in range(5, 17)]
    assert shown == [0.1, 0.4, 1.8, 5.9, 13.2, 20.6, 23.1, 18.4, 10.6, 4.3, 1.3, 0.3] and round(sum(share[n] for n in range(9, 14))) == 86
    assert math.isclose(sum(n * p for n, p in share.items()) / 100, 30 * (29 / 30)**30)
    f = Frame(c, (1.05, 1.05, 13.2, 5.35), (4.4, 16.6), (0, 27), range(5, 17), (0, 10, 20), xlabel="empty boxes", ylabel="percent of the throws")
    for n, p in zip(range(5, 17), shown, strict=True):
        f.bar(n, share[n], 0.72, color="muted", width=0.6, fill="#BFD0F7" if 9 <= n <= 13 else "#E5E7EB")
        x, y = f(n, share[n])
        c.text((x, y + 0.24), f"{p:.1f}", size=FINE)
    says(c, 9.6, 4.7, "blue: 86 of 100 throws", color=CHOSEN)
    x, y = f(11, 0)
    c.text((x, y + 0.85), "11", color=LOST)
    c.arrow((x, y + 1.15), (x, y + 2.0), color=LOST, width=1.3)
