"""P2, Chapter 9, fig:buf-two-days. The hydrogencarbonate of five litres of blood in a closed flask, with 70 mmol of acid coming each day."""

from _p2_09 import ACID, BASE

from chb.figlib import FULL, figure, tint

STORE = 24 * 5
LEFT = {a: [max(0, STORE - a * d) for d in (0, 1, 2)] for a in (70, 100)}
assert STORE == 120 and LEFT == {70: [120, 50, 0], 100: [120, 20, 0]}
H = 4.2 / 120


@figure("p2-09-two-days", size=(FULL, 1.95), kind="graph",
        alt="Bars for the hydrogencarbonate in five litres of blood, as if the blood stood in a closed flask. At the start there are 120 mmol. After "
            "the first day 50 are left if 70 mmol of acid come each day, and 20 if 100 come. After the second day nothing is left.")
def two_days(c):
    for k, (a, left) in enumerate(LEFT.items()):
        x0 = 10.0 * k
        c.segment((x0, 0), (x0 + 8.2, 0), width=0.9)
        for d, v in enumerate(left):
            x = x0 + 0.4 + 2.7 * d
            if v:
                c.path([(x, 0), (x + 1.8, 0), (x + 1.8, H * v), (x, H * v)], closed=True, fill=tint(BASE, 0.45), color="ink", width=0.7)
            if d:
                c.path([(x, H * v), (x + 1.8, H * v), (x + 1.8, H * left[d - 1]), (x, H * left[d - 1])], closed=True, color=ACID,
                       dash="dashed", width=0.8)
            c.text((x + 0.9, H * (left[d - 1] if d else v)), f"{v} left" if d else str(v), pos="above", gap=3)
            c.text((x + 0.9, 0), ("at the start", "day 1", "day 2")[d], pos="below", gap=4)
        c.text((x0 + 4.1, 5.5), f"{a} mmol of acid each day", pos="center", color=ACID)
    c.view(-0.4, 18.6, -0.9, 5.9)
