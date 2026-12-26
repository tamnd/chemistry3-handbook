"""S15, Chapter 1, fig:gra-how-to-say-it. Five numbers of the chapter in three ways."""

from _s15 import page, table

from chb.figlib import FULL, figure

ROWS = [["people in the world", "8,200,000,000", r"$8.2 \times 10^{9}$", "eight point two times ten to the nine"],
        ["grains in the bag", "50,000", r"$5 \times 10^{4}$", "five times ten to the four"],
        ["one grain, in g", "0.020", r"$2.0 \times 10^{-2}$", "two times ten to the minus two"],
        ["thickness of foil, in m", "0.000 016", r"$1.6 \times 10^{-5}$", "one point six times ten to the minus five"],
        ["an atom, in m", "0.000 000 000 1", r"$10^{-10}$", "ten to the minus ten"]]
for _, plain, power, _ in ROWS:
    head, _, step = power.strip("$").rpartition("10^{")
    first = float(head.replace(r"\times", "").strip() or 1)
    assert abs(float(plain.replace(",", "").replace(" ", "")) / (first * 10.0 ** int(step.strip("}"))) - 1) < 1e-9


@figure("s15-01-how-to-say-it", size=(FULL, 1.75), kind="drawing",
        alt="A table with five rows: what it is, the number with all zeros, the number with a power of ten, and the words in English.")
def ways(c):
    page(c, FULL, 1.75)
    rows = [[f"\\footnotesize {a}", f"\\footnotesize {b.replace(',', '{,}').replace(' ', chr(92) + ',')}", p, f"\\footnotesize {w}"] for a, b, p, w in ROWS]
    table(c, 0.05, 4.35, [3.05, 2.6, 2.15, 5.55], rows, heads=["what", "with all zeros", "with a power", "you say"], high=0.73, head=0.6)
