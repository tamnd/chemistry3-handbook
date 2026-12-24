"""F6, Chapter 2, fig:alc-three-views. One ring in three views. The middle box has 12 atoms of gold and 12 of silver: 66 percent of
the mass is 51.5 percent of the atoms."""

from _f6_02 import DENSITY, FULL, GOLD, GREY, SILVER, W, alloy, ch, card, figure, page, random, ring, say, tint

SHARE = 0.66
atoms = (SHARE / 196.97) / (SHARE / 196.97 + (1 - SHARE) / 107.87)
assert abs(atoms - 0.515) < 0.001 and round(24 * atoms) == 12 and abs(alloy(SHARE, "Ag") - 15.0) < 0.05 and DENSITY["Au"] == 19.3
ORDER = [1] * 12 + [0] * 12
random.Random(11).shuffle(ORDER)


@figure("f6-02-three-views-gold", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three frames. What you see: a yellow ring. What the particles do: 24 atoms in close rows, twelve of gold and twelve of silver, of nearly the same size, mixed. What the symbols say: "
            "density is mass over volume, 15.0 grams per cubic centimetre, and so 66 percent gold if the rest is silver.")
def views(c):
    page(c, FULL, 2.3)
    w = (W - 0.4) / 3
    for k, words in enumerate(("(a) What you see", "(b) What the particles do", "(c) What the symbols say")):
        x0 = 0.1 + k * (w + 0.1)
        card(c, x0, 0.1, x0 + w, 5.0, GREY, 0.985)
        say(c, x0 + w / 2, 5.4, words)
    ring(c, 0.1 + w / 2, 2.6, 1.35, GOLD, 0.2)
    x0, r = 0.2 + w + 0.55, 0.32
    for i, gold in enumerate(ORDER):
        row, col = divmod(i, 5) if i < 0 else (i // 5, i % 5)
        x, y = x0 + 0.33 + col * 2 * r + (r if row % 2 else 0), 4.1 - row * 1.74 * r
        c.circle((x, y), r, color="#7A5A0A" if gold else "#475569", fill=tint(GOLD, 0.25) if gold else tint(SILVER, 0.55), width=0.7)
        say(c, x, y, ch("Au") if gold else ch("Ag"), size="scriptsize")
    say(c, 0.2 + 1.5 * w, 0.95, ["12 atoms of gold", "and 12 of silver"])
    x = 0.3 + 2.5 * w
    say(c, x, 4.0, r"$\varrho = \dfrac{m}{V}$", size="")
    say(c, x, 2.7, r"$= 15.0$ g/cm³", size="")
    say(c, x, 1.45, ["66 percent gold,", "if the rest is silver"])
