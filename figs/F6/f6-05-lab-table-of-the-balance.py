"""F6, Chapter 5, fig:tpo-lab-table. The sheet of the lab: the line of experiment A is filled in up to the third step."""

from _f6_05 import CREAM, FULL, POWDER, QUICK, SOURCE, W, WOOD, box, figure, page, say, tint

GAS, UNIT = POWDER - QUICK, 2.680                                 # grains of gas, and g/L for one grain in a cubic inch
assert [round(v, 2) for v in (UNIT * GAS / 7, UNIT * GAS / 8, UNIT * (GAS - 2) / 8, UNIT * (GAS + 2) / 7)] == [1.34, 1.17, 0.50, 2.11]


@figure("f6-05-lab-table-of-the-balance", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A sheet with six columns: the experiment, gas in grains, grains in one cubic inch, grams in one litre, the band, and "
            "the gases in the band. Line A: 3 1/2, 0.50 to 0.44, 1.34 to 1.17, 0.50 to 2.11, and an empty last field. The lines B "
            "and C are empty.")
def lab_table_of_the_balance(c):
    page(c, FULL, 2.1)
    edges = (0.1, 1.3, 3.2, 5.75, 8.3, 10.85, W - 0.1)
    box(c, edges[0], 0.2, edges[-1], 5.15, CREAM, WOOD, 1.0)
    box(c, edges[0], 3.75, edges[-1], 5.15, tint(WOOD, 0.8), WOOD, 1.0)
    for x in edges[1:-1]:
        c.segment((x, 0.2), (x, 5.15), color=WOOD, width=0.6)
    for y in (2.55, 1.38):
        c.segment((edges[0], y), (edges[-1], y), color=WOOD, width=0.6)
    heads = ([""], ["1. gas,", "grains"], ["2. grains in one", "cubic inch"], ["2. density,", "g/L"], ["3. band,", "g/L"], ["4. gases", "in the band"])
    for a, b, words in zip(edges, edges[1:], heads, strict=False):
        say(c, (a + b) / 2, 4.68, words, lead=0.46)
    for k, name in enumerate("ABC"):
        say(c, 0.7, 3.15 - 1.18 * k, rf"\textbf{{{name}}}", size="normalsize")
    row = (r"3 $\tfrac12$", f"{GAS / 7:.2f} to {GAS / 8:.2f}", f"{UNIT * GAS / 7:.2f} to {UNIT * GAS / 8:.2f}", f"{UNIT * (GAS - 2) / 8:.2f} to {UNIT * (GAS + 2) / 7:.2f}")
    for a, b, words in zip(edges[1:], edges[2:], row, strict=False):
        say(c, (a + b) / 2, 3.15, words, color=SOURCE)
