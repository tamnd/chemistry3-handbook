"""M3, Chapter 6, fig:jnc-opening. Two clear caps, two colours, two voltages."""

from _m3_06 import BACK, DIODES, FULL, METAL, RED, figure, lamp, page, say, visible

COLOURS = "real"
V = {name: volt for name, _, volt in DIODES}
assert (V["red"], V["blue"]) == (1.78, 2.45)


@figure("m3-06-opening-two-clear-lamps", size=(FULL, 2.7), kind="drawing",
        alt="Two diodes of the same shape stand side by side. Both caps are clear and colourless. In the left one a small point shines red, in the right one a small point shines blue. "
            "Under the left one stands 1.78 volts, under the right one 2.45 volts.")
def two(c):
    page(c, FULL, 2.7)
    c.polygon([(0.4, 1.2), (12.9, 1.2), (12.9, 1.45), (0.4, 1.45)], color=None, fill=METAL, layer=BACK)
    for x, ink, volt in ((3.6, RED, V["red"]), (9.7, visible(467), V["blue"])):
        lamp(c, x, 2.7, 2.5, ink, legs=1.25)
        say(c, x, 0.65, f"begins to glow at {volt:.2f} V")
    say(c, 6.65, 4.6, "the same", "clear cap")
    c.path([(5.75, 4.4), (5.0, 4.4)], color="muted", width=0.8, arrow="->")
    c.path([(7.55, 4.4), (8.3, 4.4)], color="muted", width=0.8, arrow="->")
