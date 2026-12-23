"""E1, Chapter 1, fig:soa-soap-lost. The soap that 5 L of water take before a lather stays, for four hardnesses."""

from _e1 import page
from _e1_01 import SCUM, STRUT

from chb.figlib import figure
from chb.figlib import physics as pl

LITRES, CARBONATE, SOAP = 5.0, 100.09, 306.47     # L, and g/mol


def lost(hardness):
    """Grams of sodium stearate for a hardness in mg/L: two soap ions for each calcium ion."""
    return 2 * LITRES * hardness / 1000 / CARBONATE * SOAP


@figure("e1-01-soap-lost-in-a-basin", size=(4.77, 2.5), kind="graph",
        alt="Four bars. With 50 milligrams of calcium carbonate in a litre, 5 litres of water take 1.5 grams of soap, with 150 they take 4.6 grams, with "
            "250 they take 7.7 grams, and with 350 they take 10.7 grams.")
def soap_lost(c):
    page(c, 4.77, 2.5)
    f = pl.Frame(c, (0, 4), (0, 12), box=(1.2, 1.35, 11.6, 5.6))
    f.axes("", r"\text{soap}", yunit=r"\text{g}", xticks=[], yticks=[0, 2, 4, 6, 8, 10])
    values = [(h, lost(h)) for h in (50, 150, 250, 350)]
    assert [round(v, 1) for _, v in values] == [1.5, 4.6, 7.7, 10.7]
    for k, (h, v) in enumerate(values):
        c.path([f(k + 0.22, 0), f(k + 0.78, 0), f(k + 0.78, v), f(k + 0.22, v)], closed=True, color="#55514A", width=0.8, fill=SCUM)
        c.text((f(k + 0.5, 0)[0], f(0, v)[1] + 0.24), STRUT + f"{v:.1f} g")
        c.text((f(k + 0.5, 0)[0], 1.0), STRUT + str(h))
    c.text((6.4, 0.45), STRUT + "hardness of the water, in mg of calcium carbonate in a litre")
