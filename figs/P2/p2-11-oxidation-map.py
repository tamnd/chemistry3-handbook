"""P2, Chapter 11, fig:ele-oxidation-map. Nitrogen has all nine oxidation numbers from -3 to +5."""

from _p2_11 import ELECTRON, signed

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

# the species, its hydrogen atoms (+1), its oxygen atoms (-2), its nitrogen atoms and its name
ROWS = (("NH3", "ammonia"), ("N2H4", "hydrazine"), ("NH2OH", "hydroxylamine"), ("N2", "nitrogen"),
        ("N2O", "nitrous oxide"), ("NO", "nitric oxide"), ("HNO2", "nitrous acid"), ("NO2", "nitrogen dioxide"),
        ("HNO3", "nitric acid"))
NUMBERS = []
for species, _ in ROWS:
    a = ch.atoms_of(species)
    NUMBERS.append((2 * a.get("O", 0) - a.get("H", 0)) / a["N"])
assert NUMBERS == list(range(-3, 6))


@figure("p2-11-oxidation-map", size=(FULL, 2.35), kind="graph",
        alt="A line with the numbers from minus three to plus five. Above each number is one substance with nitrogen: "
            "ammonia at minus three, hydrazine, hydroxylamine, nitrogen at zero, nitrous oxide, nitric oxide, nitrous "
            "acid, nitrogen dioxide, and nitric acid at plus five. An arrow to the right says that nitrogen loses "
            "electrons, and one to the left that it gains them.")
def oxidation_map(c):
    step = 1.55
    c.segment((-3.5 * step, 0), (5.5 * step, 0), width=0.7)
    for k, ((species, name), n) in enumerate(zip(ROWS, NUMBERS, strict=True)):
        x = n * step
        c.tick((x, 0), (1, 0), length=5)
        c.text((x, -0.42), signed(int(n)))
        high = 1.75 if k % 2 else 0.55
        c.segment((x, 0.1), (x, high - 0.12), color="muted", width=0.4)
        c.rounded_rect(x - 0.68, high - 0.1, x + 0.68, high + 0.5, 0.1, color="muted", width=0.5,
                       fill=tint(ELECTRON, 0.92 if species != "N2" else 0.7))
        c.label((x, high + 0.2), ch.tex(species), pos="center")
        c.text((x, high + 0.78), name, size="footnotesize")
    for a, b, words in ((0.35, 5.3, "N loses electrons"), (-0.35, -3.3, "N gains electrons")):
        c.arrow((a * step, -1.05), (b * step, -1.05), color=ELECTRON)
        c.text(((a + b) / 2 * step, -1.4), words, color=ELECTRON)
