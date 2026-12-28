"""T6, Chapter 8, Section 2. The ten points of the invented pulse and the row of 3.3 tanks."""

from _t6 import A, TANK, curve, page, plot, ring, says, words
from _t6_08 import E_PULSE, FULL, MEAN, TIME, WIDTH, figure, same, tanks_e

H = 2.9
N = (MEAN / WIDTH) ** 2
same(N, 3.3, 1)


@figure("t6-08-fit-the-row", size=(FULL, H), kind="graph",
        alt="Ten open rings, the shares of the invented pulse for each minute from zero to nine, with the highest at two minutes. A blue curve of a row of 3.3 tanks with the same mean and the same spread goes close to the rings. At one minute the ring lies above the curve.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 11.6, 5.9), (0, 10), (0, 0.27), (0, 2, 4, 6, 8, 10), (0, 0.1, 0.2), "time in min", "$E$ in 1/min")
    curve(c, at, lambda t: tanks_e(N, t / MEAN) / MEAN, 0, 10, TANK, width=2.2)
    for t, e in zip(TIME, E_PULSE, strict=True):
        ring(c, *at(t, e), colour=A, r=0.11)
    words(c, 8.4, 5.3, "a row of 3.3 tanks", colour=TANK)
    words(c, 8.4, 4.75, r"$\bar t = 3.35$ min, $\sigma = 1.84$ min", colour="mutedtext")
    c.segment((6.75, 5.15), at(3.6, tanks_e(N, 3.6 / MEAN) / MEAN), color=TANK, width=0.9)
    says(c, 13.3, 0.3, "invented points; model with the same mean and spread")
