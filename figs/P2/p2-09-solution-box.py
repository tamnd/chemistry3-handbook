"""P2, Chapter 9, fig:buf-solution-box. The answer to the drawing problem: the box after a base, and after too much base."""

from _p2_09 import partner

from chb.figlib import FULL, figure

BOXES = (("before", 8, 4, 0), ("3 OH$^-$ came", 5, 7, 0), ("10 OH$^-$ came", 0, 12, 2))
assert all(ha + a == 12 for _, ha, a, _ in BOXES)
assert BOXES[1][1] == 8 - 3 and BOXES[2][3] == 10 - 8


@figure("p2-09-solution-box", size=(FULL, 1.9), kind="particles",
        alt="Three boxes. Before: 8 molecules HA and 4 ions A-. After 3 hydroxide ions: 5 HA and 7 A-. After 10 hydroxide "
            "ions: no HA, 12 A-, and 2 hydroxide ions that found no partner.")
def solution_box(c):
    for k, (words, ha, a, oh) in enumerate(BOXES):
        x0 = 6.1 * k
        c.path([(x0, 0), (x0 + 5.2, 0), (x0 + 5.2, 3.9), (x0, 3.9)], closed=True, width=0.8)
        c.text((x0 + 2.6, 4.0), words, pos="above", gap=2)
        kinds = ["HA"] * ha + ["A-"] * a + ["OH-"] * oh
        n = len(kinds)
        order = [(5 * i) % n for i in range(n)]
        cols = 4 if n == 12 else 5
        assert sorted(order) == list(range(n)), n
        for m, i in enumerate(order):
            at = (x0 + 5.0 * (m % cols + 0.5) / cols, 3.9 * (m // cols + 0.5) / 3)
            if kinds[i] == "OH-":
                c.circle(at, 0.26, n=36, fill="#2F5D9B", color="ink", width=0.7)
                c.segment((at[0] - 0.13, at[1]), (at[0] + 0.13, at[1]), width=1.3, color="#FFFFFF")
            else:
                partner(c, at, kinds[i], r=0.36)
    c.view(-0.2, 17.6, -0.2, 4.8)
