"""P2, Chapter 5, fig:far-ice-table-bars. Start and end of three bulbs with hydrogen, iodine and hydrogen iodide at 700 K."""

from _p2_05 import BACKWARD, X_BACK, X_EVEN, X_ODD, q_hi

from chb.figlib import FULL, figure

BULBS = [("from both elements", (1, 1, 0), X_EVEN), ("from hydrogen iodide", (0, 0, 2), X_BACK), ("with more iodine", (1, 2, 0), X_ODD)]
ENDS = [(h - x, i - x, hi + 2 * x) for _w, (h, i, hi), x in BULBS]
assert [" ".join(f"{v:.2f}" for v in e) for e in ENDS] == ["0.21 0.21 1.58", "0.21 0.21 1.58", "0.06 1.06 1.88"]
assert all(abs(q_hi(x, *start) - 55) < 1e-6 for _w, start, x in BULBS)


@figure("p2-05-ice-table-bars", size=(FULL, 2.35), panels=3, share=True, kind="graph",
        alt="Bars for the amounts of hydrogen, iodine and hydrogen iodide in three bulbs, at the start as an empty bar and at the "
            "end as a full one. From 1 mole of each element, and from 2 moles of hydrogen iodide, the end is the same: 0.21, 0.21 "
            "and 1.58 moles. From 1 mole of hydrogen and 2 of iodine it is 0.06, 1.06 and 1.88.")
def ice_table_bars(*panels):
    names = (r"\mathrm{H_2}", r"\mathrm{I_2}", r"\mathrm{HI}")
    for c, (word, start, _x), end in zip(panels, BULBS, ENDS, strict=True):
        c.segment((-0.1, 0), (4.6, 0), width=0.8)
        for k, (a, b, name) in enumerate(zip(start, end, names, strict=True)):
            x = 0.15 + 1.55 * k
            c.path([(x, 0), (x, 1.5 * a), (x + 0.42, 1.5 * a), (x + 0.42, 0)], color="muted", width=0.9, dash="dashed")
            c.path([(x + 0.66, 0), (x + 0.66, 1.5 * b), (x + 1.08, 1.5 * b), (x + 1.08, 0)], closed=True, width=0.7, color="ink",
                   fill="accent" if k == 2 else BACKWARD)
            c.text((x + 0.87, 1.5 * b), f"{b:.2f}", pos="above", gap=2)
            c.label((x + 0.54, 0), name, pos="below", gap=5)
        c.view(-0.2, 4.7, -0.6, 3.6)
        c.caption = word
