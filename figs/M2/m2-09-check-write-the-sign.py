"""Check question: a layer of salt with four faults to be named."""

from _m2_defects import *

S = 0.84


@figure("m2-09-check-write-the-sign", size=(4.0, 2.35), aspect="auto", kind="drawing",
        alt="A layer of sodium and chloride ions with four faults and the letters a to d beside them: a is a dashed ring on a chloride place, b is a potassium ion on a sodium place, "
            "c is a strontium ion on a sodium place, d is a dashed ring on a sodium place.")
def four(c):
    page(c, 4.0, 2.35)
    spots = {"a": (2, 3), "b": (5, 3), "c": (3, 1), "d": (7, 1)}
    at = layer(c, 1.0, 1.05, 10, 5, S, faults={(2, 3): None, (5, 3): "K+", (3, 1): "Sr2+", (7, 1): None})
    for w, (i, j) in spots.items():
        p = at(i, j)
        c.circle((p[0] + 0.5 * S, p[1] + 0.5 * S), 0.17, fill="white", color="ink", width=0.8)
        words(c, p[0] + 0.5 * S, p[1] + 0.5 * S, w)
    note(c, 9.9, 0.2, "ideal, invented for this page")
