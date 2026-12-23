"""S15, Chapter 10, fig:lit-check-state. Four samples, each with its state."""

from _s15 import page, table

from chb.figlib import FULL, figure


@figure("s15-10-check-state", size=(0.95 * FULL, 1.95), kind="drawing",
        alt="A table with four samples. A: helium, 2 mol, 0 degrees and 1 bar. B: oxygen, 0.5 mol, 25 degrees and 1 bar. C: methane, 1 mol, 25 degrees and 5 bar. D: water, 1 mol, liquid at 25 degrees and 1 bar.")
def draw(c):
    page(c, 0.95 * FULL, 1.95)
    table(c, 0.5, 4.5, [1.6, 3.8, 2.6, 3.8], [["A", "helium", "2 mol", "0 °C, 1 bar"], ["B", "oxygen", "0.5 mol", "25 °C, 1 bar"], ["C", "methane", "1 mol", "25 °C, 5 bar"],
          ["D", "water, liquid", "1 mol", "25 °C, 1 bar"]], heads=["", "sample", "amount", "state"], high=0.82)
