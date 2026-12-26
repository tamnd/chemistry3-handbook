"""F6, Chapter 3, fig:scp-glass. Sand and the salt of ashes join in the fire to one glass, and the fire does not part them again."""

from _f6_03 import FULL, GLASS, GREY, SLIP, W, arrow, canvas, card, figure, flames, grain, math, random, say, tint

SAND, SALT = "#C9A15A", "#64748B"
rnd = random.Random(5)
SPOTS = [(i % 6, i // 6) for i in range(24)]
KIND = [0] * 16 + [1] * 8                           # 16 portions of sand, 8 of the salt; the same numbers in the glass
rnd.shuffle(KIND)
assert KIND.count(0) == 16 and KIND.count(1) == 8


@figure("f6-03-glass-does-not-part", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Left a heap of 16 sand grains and 8 pieces of ash salt. An arrow with a flame leads to one clear piece of glass in which the same portions sit side by side with no border. "
            "A second arrow with a flame leads on to the same piece of glass again: not parted.")
def joined(c):
    canvas(c, FULL, 1.75)
    for i, (u, v) in enumerate(SPOTS):
        x, y = 0.5 + 0.46 * u + 0.08 * math.sin(3 * i), 1.6 + 0.46 * v + 0.07 * math.cos(5 * i)
        grain(c, x, y, 0.2, SAND if KIND[i] == 0 else SALT, i, 0.35 if KIND[i] == 0 else 0.75, 7 if KIND[i] == 0 else 4)
    say(c, 1.65, 0.95, "sand and ash salt")
    say(c, 1.65, 0.5, "two bodies", color=GREY)
    for x0, words in ((5.2, "one glass"), (10.0, "the same glass")):
        c.polygon([(x0, 1.45), (x0 + 3.0, 1.35), (x0 + 3.15, 3.2), (x0 + 1.7, 3.45), (x0 + 0.1, 3.2)], color=GLASS, fill="#E3EEF0", width=1.3)
        for i, (u, v) in enumerate(SPOTS):
            c.circle((x0 + 0.42 + 0.45 * u, 1.68 + 0.43 * v), 0.085, color=None, fill=tint(SAND if KIND[i] == 0 else SALT, 0.35))
        say(c, x0 + 1.55, 0.95, words)
    say(c, 6.75, 0.5, "one body", color=GREY)
    say(c, 11.55, 0.5, "not parted", color=SLIP)
    for x in (3.5, 8.6):
        arrow(c, (x, 2.3), (x + 1.2, 2.3))
        flames(c, x + 0.15, x + 0.95, 2.5, 0.75, 3)
    assert 13.15 < W and card
