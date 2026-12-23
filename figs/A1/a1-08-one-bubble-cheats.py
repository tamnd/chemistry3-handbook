"""A1, Chapter 8, fig:rdx-bubble. What a bubble of air at 20 °C can add to the result, in a bottle of 300 mL."""

from _a1_08 import STRUT, WRONG, graph, page

from chb.figlib import FULL, figure

H = 2.4
AIR = 101325 * 0.2095 / (8.314463 * 293.15) * 32.00 / 1000        # mg of oxygen in a millilitre of dry air
SEEN = [(v, v * AIR / 0.300) for v in (0.1, 0.5, 1.0)]
assert round(1000 * AIR) == 279 and [f"{y:.2g}" for _, y in SEEN] == ["0.093", "0.46", "0.93"]


@figure("a1-08-one-bubble-cheats", size=(FULL, H), aspect="auto", kind="graph",
        alt="A straight line of the added oxygen against the volume of the bubble. A bubble of 0.1 millilitres adds 0.093 milligrams in a litre, 0.5 "
            "millilitres add 0.46, and 1 millilitre adds 0.93.")
def bubble(c):
    page(c, FULL, H)
    f = graph(c, (0, 1.12), (0, 1.12), (1.2, 1.15, 12.9, 5.2), "volume of the bubble, mL", "too much, mg/L", [0.2 * k for k in range(6)], [0.2 * k for k in range(6)],
              xlabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"], ylabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"])
    c.segment(f(0, 0), f(1.1, 1.1 * AIR / 0.3), color=WRONG, width=2.0)
    for v, y in SEEN:
        r = 0.36 * v ** (1 / 3)                                # the balls have the volumes of the bubbles, on one scale
        c.circle(f(v, y), r, n=40, fill="#F4FAFD", color="#4B7A94", width=1.0)
        c.arc(f(v, y), 0.65 * r, 110, 165, color="white", width=1.6)
        c.text((f(v, y)[0] + (r if v < 1 else 1.3), f(v, y)[1] + (-0.12 if v < 0.2 else -0.3 if v < 1 else -0.75)), STRUT + f"{v:g} mL: {y:.2g} mg/L",
               pos="right" if v < 1 else "left", gap=4)
