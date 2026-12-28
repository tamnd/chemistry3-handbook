"""T6, Chapter 10, section 2. Check question: where does the film stop to matter?"""

# names
from _t6 import page, plot, ring, says
from _t6_10 import REACT

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-10-check-plateau", size=(FULL, H), kind="graph",
        alt="Eight open rings: the rate against the speed of a stirrer. The rates are 1.2, 1.8, 2.2, 2.5, 2.8, 2.95, 3.0 and 3.0 at 100, 200, 300, 400, 600, 800, 1000 and 1200 turns in a minute.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.4, 6.5), (0, 1300), (0, 3.5), (0, 200, 400, 600, 800, 1000, 1200), (0, 1, 2, 3), "turns in a minute", "rate", grid=True)
    for n, r in ((100, 1.2), (200, 1.8), (300, 2.2), (400, 2.5), (600, 2.8), (800, 2.95), (1000, 3.0), (1200, 3.0)):
        ring(c, *at(n, r), REACT, r=0.12)
    says(c, 13.35, 0.35, "invented")
