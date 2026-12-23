"""S14, Chapter 12, fig:des-lab-tester. The tester with two cells, a resistor, a red LED and two paper clips."""

from _s14_12 import page

from chb.figlib import FULL, figure


@figure("s14-12-lab-tester", size=(FULL, 1.95), kind="apparatus",
        alt="A holder with two cells of 1.5 volts. From its plus end a wire goes to a resistor of 100 ohm, then to the long leg of a red LED, then to a paper clip. From the minus end a wire goes to "
            "a second paper clip. The two clips stand in a cup of water at opposite walls and do not touch.")
def tester(c):
    page(c, FULL, 1.95)
    c.rounded_rect(0.4, 1.0, 4.4, 2.1, 0.08, color="ink", width=1.0, fill="#E5E7EB")
    for k in range(2):
        x = 0.6 + 1.85 * k
        c.rounded_rect(x, 1.2, x + 1.6, 1.9, 0.08, color="ink", width=0.8, fill="#D9A441" if k else "#D9A441")
        c.path([(x + 1.6, 1.42), (x + 1.72, 1.42), (x + 1.72, 1.68), (x + 1.6, 1.68)], closed=True, color="ink", width=0.8, fill="white")
        c.text((x + 0.8, 1.55), "1.5 V", pos="center", size="footnotesize")
    c.text((0.4, 2.1), "$-$", pos="above", gap=2)
    c.text((4.4, 2.1), "$+$", pos="above", gap=2)
    c.text((2.4, 1.0), "holder with two cells", pos="below", gap=4, size="footnotesize")
    c.path([(4.4, 1.55), (5.0, 1.55), (5.0, 4.0), (5.6, 4.0)], color="#BE123C", width=1.4)
    c.path([(5.6, 3.8), (6.9, 3.8), (6.9, 4.2), (5.6, 4.2)], closed=True, color="ink", width=1.0, fill="#EAD9B8")
    c.text((6.25, 3.8), "100 ohm", pos="below", gap=4, size="footnotesize")
    c.segment((6.9, 4.0), (8.0, 4.0), color="#BE123C", width=1.4)
    c.circle((8.35, 4.0), 0.36, color="#BE123C", fill="#FCA5A5", width=1.2)
    c.text((8.35, 3.6), "red LED", pos="below", gap=4, size="footnotesize")
    c.text((7.55, 4.0), "long leg", pos="above", gap=4, size="footnotesize", color="mutedtext")
    x0, x1 = 9.6, 12.4
    c.path([(x0, 0.5), (x1, 0.5), (x1, 2.15), (x0, 2.15)], closed=True, color=None, fill="#DCEBF7")
    c.path([(x0, 2.9), (x0, 0.5), (x1, 0.5), (x1, 2.9)], color="ink", width=1.3)
    c.segment((x0, 2.15), (x1, 2.15), color="#7FA8C9", width=0.8)
    c.path([(8.71, 4.0), (9.95, 4.0), (9.95, 3.1)], color="#BE123C", width=1.4)
    c.path([(0.4, 1.55), (0.15, 1.55), (0.15, 4.7), (12.05, 4.7), (12.05, 3.1)], color="ink", width=1.4)
    for x in (9.95, 12.05):
        c.rounded_rect(x - 0.12, 0.95, x + 0.12, 3.1, 0.12, color="#4B5563", width=1.6)
        c.rounded_rect(x - 0.06, 1.2, x + 0.06, 2.9, 0.06, color="#4B5563", width=1.0)
    c.text((11.0, 0.5), "sugar or Epsom salt in water", pos="below", gap=3, size="footnotesize")
    c.text((11.0, 3.35), "paper clips", pos="center", size="footnotesize")
