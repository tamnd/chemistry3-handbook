"""A3, Chapter 11: check volts or amperes."""

from _a3_11 import DISTURB, INK, METAL, RIGHT, cup, lines, page, stick, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-check-volts-or-amperes", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Four panels. A, a stick for the pH of a pool: a wall of glass and a second electrode. B, a probe in a fish tank: a "
            "thin film and a platinum wire. C, a strip for the sugar in juice: an enzyme and a helper. D, a stick for hard water: a "
            "plastic skin with an oily liquid that takes calcium.")
def check_volts_or_amperes(c):
    page(c, FULL, 2.8)
    for k, (t, rows) in enumerate((("A", ["pH of a pool:", "a wall of glass and", "a second electrode"]), ("B", ["oxygen in a fish tank:", "a thin film in front", "of a platinum wire"]),
                                   ("C", ["sugar in juice:", "an enzyme and a helper", "on a small electrode"]), ("D", ["calcium in hard water:", "a plastic skin that", "takes calcium ions"]))):
        x, y = 0.25 + 6.6 * (k % 2), 3.7 - 3.5 * (k // 2)
        c.rounded_rect(x, y, x + 6.3, y + 3.2, 0.15, color=METAL, width=0.9)
        words(c, x + 0.35, y + 2.8, t)
        lines(c, x + 2.35, y + 2.15, rows, pos="right")
        if k == 2:
            c.polygon([(x + 0.5, y + 1.1), (x + 1.95, y + 1.1), (x + 1.95, y + 1.7), (x + 0.5, y + 1.7)], fill="white", color=INK, width=1.1)
            c.polygon([(x + 0.5, y + 1.1), (x + 0.95, y + 1.1), (x + 0.95, y + 1.7), (x + 0.5, y + 1.7)], fill=tint(RIGHT, 0.5), color=INK, width=0.9)
            c.circle((x + 0.72, y + 1.4), 0.14, fill="#FDE68A", color="#A16207", width=1.0)
            continue
        cup(c, x + 0.45, x + 2.0, y + 0.35, y + 1.9, 0.8)
        stick(c, x + 1.22, y + 0.85, y + 2.9, 0.42, bulb=k == 0)
        if k == 1:
            c.polygon([(x + 0.98, y + 0.85), (x + 1.46, y + 0.85), (x + 1.46, y + 1.03), (x + 0.98, y + 1.03)], fill=tint(DISTURB, 0.4), color=DISTURB, width=1.1, layer=4)
        if k == 3:
            c.polygon([(x + 0.98, y + 0.85), (x + 1.46, y + 0.85), (x + 1.46, y + 1.03), (x + 0.98, y + 1.03)], fill=tint(RIGHT, 0.4), color=RIGHT, width=1.1, layer=4)
