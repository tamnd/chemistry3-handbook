"""A2, Chapter 10, fig:crs-cosy-chain. The computed COSY map of butan-2-one, with its only walk."""

from _a2_10 import FULL, PROTON, STRUT, Signal, computed_cosy, drawn, figure, page, tag


@figure("a2-10-cosy-of-a-chain", size=(FULL, 3.3), aspect="auto", kind="spectrum",
        alt="The computed COSY map of butan-2-one. Signals a at 1.06, b at 2.45 and c at 2.14 stand on the diagonal. Two spots join a "
            "with b. A red line walks from a on the diagonal to the spot and to b on the diagonal. At the right the skeleton with a at "
            "the first CH3, b at the CH2 and c at the CH3 beside the C=O.")
def chain(c):
    page(c, FULL, 3.3)
    signals = [Signal(1.06, 3, ((7.3, 2),)), Signal(2.45, 2, ((7.3, 3),)), Signal(2.14, 3)]
    computed_cosy(c, (1.7, 7.3, 1.25, 6.85), signals, "abc", ("ab",), 0.7, 2.8, (2.5, 2, 1.5, 1), walk=("ab",))
    d = drawn(c, "butan-2-one", 10.7, 4.6, 1.25)
    tag(c, d, 1, "a", 200, 0.3, PROTON)
    tag(c, d, 2, "b", 90, 0.32, PROTON)
    tag(c, d, 4, "c", -20, 0.3, PROTON)
    c.text((10.7, 2.35), STRUT + "a to b: three bonds")
    c.text((10.7, 1.85), STRUT + "b to c: four bonds", color="mutedtext")
    c.text((10.7, 1.35), STRUT + "a to c: five bonds", color="mutedtext")
