"""P3, Chapter 6, fig:gib-check-most-work. A battery with its two numbers, its work and an open question."""

from _p3_06 import FREE, GREY, STOCK, border, crossing, page, say, tint

from chb.figlib import WIDE, figure

H = 2.1


@figure("p3-06-check-most-work", size=(WIDE, H), kind="drawing",
        alt="A dashed border around a battery at 25 degrees Celsius. Inside: delta G is minus 200 kilojoules and delta H is minus 230 kilojoules. An arrow of work leaves, minus 180 kilojoules. An arrow of heat leaves with a question mark.")
def battery(c):
    page(c, WIDE, H)
    s = border(c, 5.4, 2.6, 4.2, 3.2, name="a battery, 25 °C, one mole")
    c.polygon([(4.35, 2.95), (6.35, 2.95), (6.35, 3.85), (4.35, 3.85)], fill=tint(GREY, 0.5), color=STOCK, width=1.0)
    c.polygon([(6.35, 3.2), (6.55, 3.2), (6.55, 3.6), (6.35, 3.6)], fill=tint(GREY, 0.2), color=STOCK, width=1.0)
    say(c, 4.65, 3.4, "$-$", size="large")
    say(c, 6.05, 3.4, "$+$", size="large")
    say(c, 5.4, 2.3, r"$\Delta G = -200$ kJ", FREE)
    say(c, 5.4, 1.65, r"$\Delta H = -230$ kJ")
    crossing(c, s, "right", "work", -180, unit="kJ", full=230, length=2.4, words="$w'$ = $-180$ kJ")
    crossing(c, s, "left", "heat", -50, unit="kJ", full=230, length=2.4, words="heat: ?")
