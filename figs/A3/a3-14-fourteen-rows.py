"""A3, Chapter 14: fourteen rows."""

from _a3_14 import ANALYTE, RIGHT, page, table
from chb.figlib import FULL, figure


@figure("a3-14-fourteen-rows", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table of fourteen instruments with four columns: the instrument, what it answers to, what it wants to have, and what "
            "happens to the sample. The rows four to six answer to atoms, two, three and seven to twelve to molecules, thirteen to "
            "ions, and one and fourteen to the whole sample.")
def fourteen_rows(c):
    page(c, FULL, 3.1)
    blue, brown, green, violet = ANALYTE, "#A16207", RIGHT, "#86198F"
    rows = [["instrument", "answers to", "wants to have", "the sample"],
            ["1  scale", "the whole: its mass", "all that keeps still", "stays whole"],
            ["2  coloured light", "molecules with a colour", "a clear solution", "a part is used"],
            ["3  glow", "molecules that glow", "a thin solution", "a part is used"],
            ["4  flame", "atoms, one element", "a solution", "a part is burned"],
            ["5  plasma", "atoms, many elements", "a solution", "a part is burned"],
            ["6  X-ray fluorescence", "atoms, light ones hardly", "a solid or a liquid", "stays whole"],
            ["7  infrared light", "molecules, their bonds", "a skin, little water", "stays whole"],
            ["8  Raman light", "molecules, their bonds", "no glow of its own", "stays whole"],
            ["9  thin layer, paper", "molecules that part", "a drop of solution", "a drop is used"],
            ["10  gas column", "molecules that fly", "a gas, or what can fly", "a part is used"],
            ["11  liquid column", "molecules in a liquid", "a clear solution", "a part is used"],
            ["12  mass spectrometer", "molecules, their mass", "what can be an ion", "a trace is used"],
            ["13  electrode", "ions", "a solution in water", "stays, is touched"],
            ["14  two pans", "the whole: how it melts", "a few mg of a solid", "is melted"]]
    kind = {1: green, 14: green, 4: brown, 5: brown, 6: brown, 13: violet}
    table(c, 0.1, 7.6, (3.3, 3.55, 3.3, 3.05), rows, row=0.49, first="all", colours={(k, 1): kind.get(k, blue) for k in range(1, 15)})
