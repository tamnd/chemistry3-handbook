"""T4, Chapter 9, fig:crk-three-views-cracking. What you see, what the molecules do, and what we write."""

from _t4_09 import FULL, GREY, MASS, arrow, figure, page, small, tint, words

H = 2.35


@figure("t4-09-three-views-cracking", size=(FULL, H), kind="drawing",
        alt="Three panels. What you see: a glowing tube in a fire. What the molecules do: one ethane becomes one ethene and one hydrogen, in a gas "
            "with steam. What we write: the equation from ethane to ethene and hydrogen, with 136.9 kilojoules per mole.")
def views(c):
    page(c, FULL, H)
    for k, name in enumerate(("what you see", "what the molecules do", "what we write")):
        x = 0.25 + 4.4 * k
        c.rounded_rect(x, 0.3, x + 4.15, 5.1, 0.12, color=GREY, width=0.8)
        words(c, x + 2.07, 5.5, name)
    c.polygon([(0.7, 0.75), (3.95, 0.75), (3.95, 4.6), (0.7, 4.6)], fill=tint("#D9480F", 0.88), color="#8F5B00", width=1.0)
    way = [(1.3, 5.0), (1.3, 1.7), (2.0, 1.7), (2.0, 4.1), (2.7, 4.1), (2.7, 1.7), (3.4, 1.7), (3.4, 5.0)]
    c.path(way, color="#7C2D12", width=7.0)
    c.path(way, color=tint("#D9480F", 0.25), width=5.2)
    for j in range(6):
        x = 0.98 + 0.54 * j
        c.path([(x - 0.13, 0.8), (x - 0.09, 1.1), (x, 1.4), (x + 0.09, 1.1), (x + 0.13, 0.8)], color="#B91C1C", width=0.9, fill=tint("#D9480F", 0.4), closed=True)
    for x, y, what, turn in ((5.3, 4.4, "ethane", 20), (7.9, 4.3, "steam", 0), (6.6, 4.0, "ethane", -40), (5.2, 0.95, "steam", 0), (7.0, 1.0, "ethane", 65), (8.2, 1.2, "steam", 0),
                             (5.4, 2.6, "ethane", 90), (7.5, 2.9, "ethene", 20), (8.2, 2.25, "hydrogen", 40)):
        small(c, x, y, what, r=0.2, turn=turn)
    arrow(c, [(5.9, 2.6), (6.9, 2.6)], colour=MASS)
    c.text((11.12, 3.3), r"$\mathrm{C_2H_6 \;\rightleftharpoons\; C_2H_4 + H_2}$", pos="center")
    words(c, 11.12, 2.3, "needs 136.9 kJ/mol", colour="#B91C1C")
    words(c, 11.12, 1.5, "1 molecule gives 2")
