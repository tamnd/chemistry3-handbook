"""T4, Chapter 7: a day with three prices and two ways to run a cell."""

from _t4_07 import bars, cell_volts, ENERGY, graph, GREY, page, PER_VOLT, SALT_INK, says, SODA_INK, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-07-follow-the-grid", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs over the 24 hours of a day. Above, the price of electricity: 8 hours at 20, 8 hours at 70, 8 hours at 140 euros for a megawatt-hour. Below, the current: a dashed line always at 5, and a stepped line at 7, 5 and 3 kiloamperes for each square metre. At the right: steady 1943 kilowatt-hours and 149 euros for a tonne of soda, following 1979 kilowatt-hours and 115 euros.")
def f(c):
    page(c, FULL, H)
    g = graph(c, (0, 24), (0, 150), (1.5, 4.5, 8.6, 6.4), (0, 8, 16, 24), (0, 50, 100, 150), "", "price, euros for 1 MWh", xl=("", "", "", ""))
    f = graph(c, (0, 24), (0, 8), (1.5, 1.35, 8.6, 3.3), (0, 8, 16, 24), (0, 2, 4, 6, 8), "hour of the day", r"current, kA/m\textsuperscript{2}", down=0.75)
    prices, follow = (20, 70, 140), (7, 5, 3)
    for k in range(3):
        bars(c, g, 8 * k, 8 * k + 8, 0, prices[k], ENERGY, 0.75)
        words(c, g(8 * k + 4, 0)[0], g(0, prices[k])[1] - 0.25 if k else g(0, 20)[1] + 0.25, str(prices[k]), colour=ENERGY)
    c.path([f(0, 7), f(8, 7), f(8, 5), f(16, 5), f(16, 3), f(24, 3)], color=SALT_INK, width=2.0)
    c.segment(f(0, 5), f(24, 5), color=GREY, width=1.4, dash="dashed")
    cost = lambda js: (sum(j * cell_volts(j, 0) for j in js) / sum(js) * PER_VOLT["caustic soda"], sum(j * cell_volts(j, 0) * p for j, p in zip(js, prices)) / sum(js) * PER_VOLT["caustic soda"] / 1000)
    steady, moved = cost((5, 5, 5)), cost(follow)
    assert [round(v) for v in steady + moved] == [1943, 149, 1979, 115]
    words(c, 11.2, 5.9, "for 1 t of caustic soda")
    for y, name, (kwh, euro), ink in ((4.9, "always 5", steady, GREY), (3.0, "7, 5 and 3", moved, SALT_INK)):
        words(c, 11.2, y, name, colour=ink)
        words(c, 11.2, y - 0.5, f"{kwh:.0f} kWh", colour=ink)
        words(c, 11.2, y - 1.0, f"{euro:.0f} euros", colour=ink)
    says(c, 13.3, 0.35, "invented prices, volts of the model")
