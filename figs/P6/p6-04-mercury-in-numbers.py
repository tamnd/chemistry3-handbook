"""P6, Chapter 4, fig:mon-mercury-table. The two roads as two short bills."""

from _p6_04 import ATM, FULL, GREY, SMALL, STORE, WAY, card, entropy, page, words

from chb.figlib import figure


@figure("p6-04-mercury-in-numbers", size=(FULL, 2.5), kind="drawing",
        alt="Two bills. The road down: vapour at 356.58 degrees Celsius and 1 atm, from the mass, 190.40; vaporization, from a "
            "pressure gauge, minus 94.10; cooling to minus 38.88, from heats, minus 27.24; liquid 69.06. The road up: solid "
            "from the cold, from heats, 60.00; melting, from a heat, plus 9.96; liquid 69.96.")
def f(c):
    page(c, FULL, 2.5)
    gas = entropy("Hg", 629.73, ATM)
    up = 4.184 * 14.34, 4.184 * 2.38
    down = (gas, -94.0956, -27.2412)
    assert abs(sum(down) - 69.065) < 0.002 and [f"{v:.2f}" for v in up] == ["60.00", "9.96"]
    bills = ((0.3, "the road down", WAY, (("vapour, 356.58 °C, 1 atm", "from the mass of an atom", "190.40"),
                                          ("vaporization", "from a pressure gauge", "−94.10"),
                                          ("cooling to −38.88 °C", "from heats of the liquid", "−27.24")), "69.06"),
             (7.0, "the road up", STORE, (("solid at −38.88 °C", "from heats in the cold", "60.00"),
                                          ("melting", "from one heat", "+9.96")), "69.96"))
    for x, title, color, rows, total in bills:
        card(c, x, 5.35, x + 6.1, 6.1, title, color=color)
        for i, (a, b, v) in enumerate(rows):
            y = 4.85 - 1.05 * i
            words(c, x + 0.1, y, a, pos="right")
            words(c, x + 0.1, y - 0.43, b, pos="right", size=SMALL, color=GREY)
            words(c, x + 6.0, y, v, pos="left")
        c.segment((x, 1.75), (x + 6.1, 1.75), width=1.0)
        words(c, x + 0.1, 1.35, "liquid at −38.88 °C", pos="right")
        words(c, x + 6.0, 1.35, total, pos="left", color=color)
        c.segment((x, 0.98), (x + 6.1, 0.98), width=1.0)
    words(c, 6.7, 0.45, "J/(K mol)", size=SMALL, color=GREY)
