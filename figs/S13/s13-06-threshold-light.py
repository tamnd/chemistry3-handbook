"""S13, Chapter 6, fig:tea-threshold-light. The energy of one packet of light against its wavelength, with the price of sodium."""

from _s13 import page
from _s13_06 import HC, PRICES

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import physics as ph

PRICE = PRICES["Na"][0]
EDGE = HC / PRICE
assert round(EDGE) == 241 and f"{HC / 589:.1f}" == "2.1" and f"{HC / 230:.2f}" == "5.39"


@figure("s13-06-threshold-light", size=(FULL, 2.9), kind="graph",
        alt="The energy of one packet of light against its wavelength from 200 to 700 nanometres. The curve falls from 6.2 to 1.8 "
            "electronvolts. A dashed line marks the price of the first electron of sodium, 5.139 electronvolts. The curve meets it "
            "at 241 nanometres. To the left the packets are large enough and ions appear. A mark at 230 nanometres lies there. A "
            "mark for yellow light at 589 nanometres has only 2.1 electronvolts and lies far below the line.")
def threshold(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (200, 700), (0, 7), box=(1.3, 1.0, 11.4, 6.7))
    c.path([f(200, 0), f(EDGE, 0), f(EDGE, 7), f(200, 7)], closed=True, color=None, fill=tint("#0F6868", 0.82), layer=FILL)
    f.axes(r"\text{Wavelength}", r"\text{Energy of one packet}", "nm", "eV", xticks=range(200, 701, 100), yticks=range(0, 8), grid=False)
    f.curve(lambda w: HC / w, 200, 700, width=1.5)
    c.path([f(200, PRICE), f(700, PRICE)], color="ink", width=0.8, dash="dashed")
    c.text(f(700, PRICE), "the price, 5.139 eV", pos="above left", gap=3)
    c.path([f(EDGE, 0), f(EDGE, 7)], color="#0F6868", width=1.2)
    c.text(f(EDGE + 6, 0.55), "241 nm", pos="right", color="#0F6868")
    c.text(f(EDGE + 6, 6.55), "ions on this side", pos="right", color="#0F6868")
    c.arrow(f(EDGE + 4, 6.55), f(EDGE - 25, 6.55), color="#0F6868", width=0.9)
    for w, words, pos, d in ((230, "230 nm: 5.39 eV", "right", (0.5, 0.12)), (589, "yellow, 589 nm: 2.1 eV", "above", (0, 0.1))):
        c.point(f(w, HC / w), r=2.8, color="ink")
        c.text(f(w, HC / w) + d, words, pos=pos)
    c.text(f(405, 0.55), "violet", pos="center", size="footnotesize", color="mutedtext")
    c.text(f(660, 0.55), "red", pos="center", size="footnotesize", color="mutedtext")
