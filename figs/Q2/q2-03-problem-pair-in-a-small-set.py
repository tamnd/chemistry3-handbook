"""Q2, Chapter 3, fig:bas-problem-pair. The pair of waters by MP2 in four sets, for a problem. Data: data/Q2/two-waters, pull.csv."""
from _q2_03 import FULL, SET, figure, num, page, printed, table


@figure("q2-03-problem-pair-in-a-small-set", size=(FULL * 0.95, 1.7), kind="drawing",
        alt="A table with four sets, their number of functions for the pair, the plain difference and the difference with borrowed functions, both in kilojoules per mole.")
def problem(c):
    page(c, FULL * 0.95, 1.7)
    data = {r["set"]: r for r in table("two-waters", "pull") if r["method"] == "MP2"}
    body = [(SET[s], data[s]["functions"], num(float(data[s]["plain_kJ_mol"]), 1), num(float(data[s]["borrowed_kJ_mol"]), 1)) for s in ("6-31g*", "cc-pvdz", "cc-pvtz", "aug-cc-pvtz")]
    printed(c, 0.1, 4.2, (3.1, 2.7, 3.2, 3.6), ("MP2 in the set", "functions", "plain, kJ/mol", "loan off, kJ/mol"), body, step=0.78)
