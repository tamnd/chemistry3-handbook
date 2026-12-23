"""A2, Chapter 10, fig:crs-overlap. The computed COSY and HSQC maps of a ketone C6H12O, for a problem."""

from _a2_10 import FULL, HSQC, Axis, Signal, carbon_side, comb, computed_cosy, figure, frame, page, spots


@figure("a2-10-problem-overlap", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Left a computed COSY map with signals at 2.41, 1.60, 1.05 and 0.92 ppm. Spots join 2.41 with 1.60, 2.41 with 1.05 and 1.60 with 0.92. Right the "
            "HSQC map: two spots at 2.41, with 44.4 and 35.9, and one each at 1.60 with 17.4, 1.05 with 7.9 and 0.92 with 13.8.")
def overlap(c):
    page(c, FULL, 3.0)
    signals = [Signal(2.41, 4, ((7.3, 3),)), Signal(1.60, 2, ((7.4, 5),)), Signal(1.05, 3, ((7.3, 2),)), Signal(0.92, 3, ((7.4, 2),))]
    computed_cosy(c, (1.15, 5.95, 1.25, 6.35), signals, "    ", ("01", "02", "13"), 0.6, 2.8, (2.5, 2, 1.5, 1), side=0.9, r=0.1, xaxis="COSY, shifts in ppm")
    across, down = Axis([(2.8, 0.6, 7.7, 12.5)]), Axis([(4, 48, 6.35, 1.25)])
    frame(c, across, down, (2.5, 2, 1.5, 1), (10, 20, 30, 40), "HSQC, proton across, carbon down")
    comb(c, across, 6.41, 0.9, signals)
    carbon_side(c, down, 7.62, {"": 35.9, " ": 44.4, "  ": 17.4, "   ": 13.8, "    ": 7.9})
    spots(c, across, down, ((2.41, 35.9), (2.41, 44.4), (1.60, 17.4), (1.05, 7.9), (0.92, 13.8)), HSQC, 0.11)
