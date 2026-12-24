"""O2, Chapter 14, fig:ser-four-acts. The four acts of a serine protease, from the record of the mechanism."""

from _o2_14 import CENTRE, ENZYME, IN, OUT, TRAFFIC, frame, mark, move, page, panel, step, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.6
ACTS = ((1, "A", "serine comes in", {6: IN, 4: OUT}, (9, 6)), (2, "L", "the amine goes", {4: OUT}, (3,)), (4, "A", "water comes in", {14: IN, 6: OUT}, (9, 14)),
        (5, "L", "serine goes", {6: OUT, 14: IN}, (3,)))


@figure("o2-14-act-one-to-four", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames with curved arrows. Each shows an acyl group with a teal carbon atom over a violet floor with the oxygen atom of serine and the ring of histidine. Act 1, add: the "
            "ring takes the proton of the serine, whose oxygen atom attacks the C=O. Act 2, leave: the pair of O minus comes back, and the amine leaves with a proton from the ring. Act 3, "
            "add: the ring takes a proton of a water molecule, which attacks the ester. Act 4, leave: serine goes with a proton from the ring.")
def acts(c):
    page(c, FULL, H)
    m = step("serine-protease-four-acts")
    b, w, h = 0.64, 6.6, 4.45
    for k, (state, letter, name, colours, pairs) in enumerate(ACTS):
        x0, y0 = 0.08 + (w + 0.1) * (k % 2), 0.08 + (h + 0.08) * (1 - k // 2)
        panel(c, x0, y0, x0 + w, y0 + h, "muted", 0.98)
        c.polygon([(x0 + 0.05, y0 + 0.05), (x0 + w - 0.05, y0 + 0.05), (x0 + w - 0.05, y0 + 0.8), (x0 + 0.05, y0 + 0.8)], fill=tint(ENZYME, 0.86), color=None, layer=FILL)
        _, at = frame(c, m, state, x0 + 2.35, y0 + 2.12, bond=b, names={1: "R", 5: "R'", 7: ""} if k < 2 else {1: "R", 7: ""},
                      colours=colours | {8: TRAFFIC, 15: TRAFFIC}, pairs=pairs)
        mark(c, at(2), CENTRE, k=0.6)
        c.path([at(7), (at(7)[0], y0 + 0.8)], color="ink", width=1.1)
        words(c, x0 + 0.25, y0 + h - 0.4, f"act {k + 1}", pos="right")
        move(c, letter, x0 + 1.4, y0 + h - 0.4, 0.21)
        words(c, x0 + w - 0.2, y0 + h - 0.4, name, IN if letter == "A" else OUT, "left")
        words(c, x0 + 1.1, y0 + 0.42, "serine", ENZYME)
        words(c, x0 + 5.05, y0 + 0.42, "histidine", ENZYME, "right")
