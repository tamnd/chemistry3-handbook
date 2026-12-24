"""A2, Chapter 10, fig:crs-check-cosy. A computed COSY map and three ketones."""

from _a2_10 import FULL, Signal, computed_cosy, figure, page, suspect


@figure("a2-10-check-cosy", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="A computed COSY map with three signals on the diagonal, at 2.58, 2.14 and 1.10 ppm. Two spots join 2.58 with 1.10. At the "
            "right stand three cards with the skeletons of pentan-2-one, pentan-3-one and 3-methylbutan-2-one.")
def check(c):
    page(c, FULL, 3.2)
    signals = [Signal(2.58, 1, ((6.9, 6),)), Signal(2.14, 3), Signal(1.10, 6, ((6.9, 1),))]
    computed_cosy(c, (1.2, 6.8, 1.25, 6.85), signals, "   ", ("02",), 0.7, 3.0, (2.5, 2, 1.5, 1), side=0.95)
    for k, name in enumerate(("pentan-2-one", "pentan-3-one", "3-methylbutan-2-one")):
        suspect(c, f"structures/{name}.yaml", 10.6, 6.75 - 2.6 * k, 5.0, 2.4, name, k + 1, bond=0.62)
