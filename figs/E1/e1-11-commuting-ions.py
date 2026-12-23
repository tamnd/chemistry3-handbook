"""E1, Chapter 11, fig:led-commuting-ions. A cell in use and on the charger, each at its start and near its end. Six ions in each picture."""

from _e1 import METAL, MINUS, page
from _e1_11 import LIQUID, WIRE, box, carbon, electron, lithium, oxide, phone, plug, words

from chb.figlib import FULL, figure

IONS = 6
# (the words over it, ions at the carbon, in the liquid, at the oxide, True while it is used)
STATES = (("in use: at the start", 4, 1, 1, True), ("in use: near the end", 1, 1, 4, True),
          ("charging: at the start", 1, 1, 4, False), ("charging: near the end", 4, 1, 1, False))
assert all(a + b + d == IONS for _, a, b, d, _ in STATES)


@figure("e1-11-commuting-ions", size=(FULL, 3.55), kind="particles",
        alt="Four pictures of one cell with six lithium ions. In use, the ions go from the carbon side at the left through the liquid to the oxide side "
            "at the right, and electrons go the same way through the wire and a phone above. On the charger both go back to the left. Each picture "
            "has six ions.")
def commuting(c):
    page(c, FULL, 3.55)
    for k, (name, left, middle, right, use) in enumerate(STATES):
        x, y = 0.25 + 6.85 * (k % 2), 4.95 - 4.2 * (k // 2)
        a, b = x + 1.55, x + 4.55
        words(c, x + 3.05, y + 3.88, name)
        c.path([(x + 0.8, y + 1.9), (x + 0.8, y + 2.9), (a + 3.95, y + 2.9), (a + 3.95, y + 1.9)], color=WIRE, width=1.5)
        if use:
            phone(c, x + 3.05, y + 2.9, 1.15)
        else:
            plug(c, x + 3.05, y + 2.9, 0.48)
        box(c, x, y, x + 6.1, y + 1.9, fill=LIQUID, width=1.0)
        r1 = carbon(c, x + 0.05, y + 0.05, a, y + 1.85, sheets=3)
        r2 = oxide(c, b, y + 0.05, x + 6.05, y + 1.85, sheets=3)
        c.segment((x + 3.05, y + 0.02), (x + 3.05, y + 1.88), color="#0369A1", width=1.6, dash="dashed")
        for x0, rooms, n in ((x + 0.45, r1, left), (b + 0.45, r2, right)):
            for i in range(n):
                lithium(c, (x0 + 0.62 * (i // 3) + 0.05 * (i % 3), rooms[i % 3]), 0.17)
        d = 1 if use else -1
        lithium(c, (x + 3.05 - 0.75 * d, y + 0.95), 0.17)
        c.arrow((x + 3.05 - 0.5 * d, y + 0.95), (x + 3.05 + 0.95 * d, y + 0.95), color=METAL, width=1.5)
        for q in (x + 1.35, x + 4.75):
            electron(c, (q, y + 2.9), 0.14)
            c.arrow((q - 0.35 * d, y + 3.2), (q + 0.45 * d, y + 3.2), color=MINUS, width=1.2)
    words(c, 1.05, 0.32, "carbon side", size="footnotesize")
    words(c, 5.8, 0.32, "oxide side", size="footnotesize")
    words(c, 3.3, 0.32, "liquid", size="footnotesize")
    lithium(c, (7.55, 0.32), 0.17)
    words(c, 7.8, 0.32, "lithium ion", pos="right", size="footnotesize")
    electron(c, (10.35, 0.32), 0.14)
    words(c, 10.55, 0.32, "electron", pos="right", size="footnotesize")
