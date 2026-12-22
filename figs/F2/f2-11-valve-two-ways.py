"""F2, Chapter 11, fig:air-valve. One tap of a double line in its three positions. The way that is open is coloured."""

from _f2_11_line import FILL, GAS, VACUUM, pipe, station

from chb.figlib import FULL, figure


@figure("f2-11-valve-two-ways", size=(FULL, 2.15), kind="drawing",
        alt="Three pictures of one tap under two tubes, with a flask below it. Left: the way to the upper tube is open, and arrows go from the flask to the pump. Middle: the tap is closed. "
            "Right: the way to the lower tube is open, and arrows go from the gas into the flask.")
def valve(c):
    c.view(0, 13.4, 0, 5.43)
    low, high = 4.1, 5.0
    for i, (state, inside, words) in enumerate((("vacuum", "vacuum", "to the pump"), ("off", "vacuum", "closed"), ("gas", "gas", "to the gas"))):
        x = 2.0 + 4.6 * i
        station(c, x, state, low, high, 2.85, flask=0.85, inside=inside)
        pipe(c, [(x - 1.75, low), (x + 1.75, low)], fill=FILL["gas"])
        pipe(c, [(x - 1.75, high), (x + 1.75, high)], fill=FILL["vacuum"])
        pipe(c, [(x + 0.5, 3.5), (x + 0.5, high - 0.13)], fill=FILL["vacuum"] if state == "vacuum" else "white", w=7.0)
        if i == 0:
            c.path([(x + 1.0, 2.6), (x + 1.0, 3.7)], color=VACUUM, width=1.6, arrow="->")
            c.segment((x + 0.8, high), (x + 1.6, high), color="ink", width=1.0, arrow="->")
        if i == 2:
            c.path([(x - 1.0, 3.7), (x - 1.0, 2.6)], color=GAS, width=1.6, arrow="->")
            c.segment((x - 1.6, low), (x - 0.8, low), color="ink", width=1.0, arrow="->")
        c.text((x, 0.35), r"\strut " + words, gap=0)
