"""F4, Chapter 8, fig:chn-fuels. How many carbons the molecules of five everyday mixtures have. Sources: the pages of Wikipedia in
refs/wikipediafuels2026.yaml."""

from _f4_chain import page, tint

from chb.figlib import FULL, figure

FIVE = (("camping gas", 3, 4, "#64748B"), ("petrol", 4, 12, "#B45309"), ("jet fuel", 9, 16, "#0F6868"), ("diesel", 9, 25, "#1D4ED8"),
        ("candle wax", 20, 40, "#BE123C"))
assert all(a < b for _, a, b, _ in FIVE)


@figure("f4-08-candle-and-fuel", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Five bars over a scale of carbons from 0 to 40: camping gas 3 to 4, petrol 4 to 12, jet fuel 9 to 16, diesel 9 to 25, candle wax 20 to 40.")
def candle_and_fuel(c):
    page(c, FULL, 2.0)
    x = lambda n: 2.6 + 0.225 * n       # noqa: E731
    for k, (name, a, b, colour) in enumerate(FIVE):
        y = 4.3 - 0.75 * k
        c.text((0.2, y), rf"\strut {name}", pos="right", gap=0)
        c.rounded_rect(x(a - 0.5), y - 0.22, x(b + 0.5), y + 0.22, 0.06, width=0.9, fill=tint(colour, 0.7), color=colour)
        c.text((x(b + 0.5) + 0.15, y), rf"\strut {a} to {b}", pos="right", gap=0, color=colour)
    c.segment((x(0), 0.82), (x(41), 0.82), width=0.9)
    for n in range(0, 41, 10):
        c.segment((x(n), 0.82), (x(n), 0.72), width=0.9)
        c.label((x(n), 0.5), str(n), pos="center", tick=True)
    c.text((x(20), 0.12), r"\strut carbons in a molecule", color="mutedtext")
