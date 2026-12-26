"""P7, Chapter 6, fig:ent-summary-map. One curve, four quantities, and the heat of a cell."""

from _p7 import page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-06-summary-map", size=(FULL, 2.9), kind="map",
        alt="A map. The voltage against the temperature has a height, a slope and a bend. The height gives the Gibbs energy, the slope the entropy, the bend the heat capacity. Gibbs energy and "
            "entropy together give the heat of the reaction and the voltage without heat. This voltage, the working voltage and the current give the heat of the cell.")
def summary(c):
    page(c, FULL, 2.9)
    top = box(c, 6.73, 6.55, 6.6, 0.8, "voltage at rest at many temperatures", strong=True)
    g = box(c, 2.2, 4.3, 3.4, 1.15, ["Gibbs energy:", "what can be work"])
    s = box(c, 6.73, 4.3, 3.4, 1.15, ["entropy:", "96.5 J for 1 mV/K"])
    k = box(c, 11.26, 4.3, 3.4, 1.15, ["heat capacity:", "least sure"])
    link(c, top, g, "height", side=-1)
    link(c, top, s, "slope", side=1)
    link(c, top, k, "bend", side=1)
    tn = box(c, 4.4, 1.55, 4.6, 1.15, ["heat of the reaction,", "voltage without heat"], strong=True)
    q = box(c, 10.7, 1.55, 4.2, 1.15, ["heat of a working cell:", "entropy and haste"], strong=True)
    link(c, g, tn)
    link(c, s, tn)
    link(c, tn, q, "current", side=1)
