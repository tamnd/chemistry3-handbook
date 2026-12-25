"""S15, Chapter 5, fig:pct-three-slips-made. Water, chalk and rust: the formula, the grams in one mole, and the slip."""

from _s15 import page, table
from _s15_05 import WALL, hue, molar, shares, shares_bar

from chb.figlib import FULL, figure

ROWS = (("water", r"\mathrm{H_2O}", {"H": 2, "O": 1}), ("chalk", r"\mathrm{CaCO_3}", {"Ca": 1, "C": 1, "O": 3}), ("rust", r"\mathrm{Fe_2O_3}", {"Fe": 2, "O": 3}))
GRAMS = {"H2": "2.016", "O1": "16.00", "Ca1": "40.08", "C1": "12.01", "O3": "48.00", "Fe2": "111.7"}


def bar(atoms):
    """The slip as a bar of 5.2 cm: each share with its symbol inside and its percent under it."""
    def draw(c, x, y):
        p = shares(atoms)
        cuts = shares_bar(c, x - 2.75, y - 0.12, 5.5, [(v / 100, f"$\\mathrm{{{s}}}$", hue(s, 0.5)) for s, v in p.items()], h=0.5)
        for v, a, b in zip(p.values(), cuts[:-1], cuts[1:], strict=True):
            c.text(((a + b) / 2, y - 0.38), rf"\strut {v:.1f}")
    return draw


def grams(atoms):
    """The sum of the grams in one mole."""
    def draw(c, x, y):
        parts = [GRAMS[f"{s}{n}"] for s, n in atoms.items()]
        assert all(abs(float(g) - WALL[s] * n) < 0.051 for g, (s, n) in zip(parts, atoms.items(), strict=True))
        c.label((x, y), rf"{' + '.join(parts)} = {molar(atoms):.4g}", pos="center")
    return draw


def name(word, tex):
    def draw(c, x, y):
        c.text((x, y + 0.22), r"\strut " + word)
        c.label((x, y - 0.24), tex, pos="center")
    return draw


@figure("s15-05-three-slips-made", size=(FULL, 2.1), kind="drawing",
        alt="A table with three lines. Water: 2.016 and 16.00 make 18.02 g, H 11.2 and O 88.8 percent. Chalk: 40.08, 12.01 and 48.00 make 100.1 g, Ca 40.0, C 12.0 and O 48.0 percent. "
            "Rust: 111.7 and 48.00 make 159.7 g, Fe 69.9 and O 30.1 percent.")
def f(c):
    page(c, FULL, 2.1)
    assert [f"{v:.1f}" for _, _, a in ROWS for v in shares(a).values()] == ["11.2", "88.8", "40.0", "12.0", "48.0", "69.9", "30.1"]
    table(c, 0.15, 5.2, (1.7, 5.2, 6.1), [(name(w, t), grams(a), bar(a)) for w, t, a in ROWS], heads=("", "grams in one mole", r"the slip, in \%"), high=1.42)
