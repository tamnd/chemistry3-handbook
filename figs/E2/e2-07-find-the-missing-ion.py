"""E2, Chapter 7: the Amazon and Mud Pond as columns of charge, each with a gap on the plus side."""

from _e2_07 import AMAZON, FULL, figure, missing, np, page, pair, rows, sides, words

H = 3.1


@figure("e2-07-find-the-missing-ion", size=(FULL, H), kind="drawing",
        alt="Two pairs of columns. Left, the Amazon: calcium, magnesium and sodium reach 0.384 millimoles, the minus ions 0.440. A dashed box fills the gap of 0.056 and asks: potassium? Right, Mud Pond: calcium 30, magnesium 27, sodium 99 and potassium 7 micromoles reach 163, sulfate and chloride 188. A dashed box fills the gap of 25 and is named: hydrogen ions, pH 4.70.")
def draw(c):
    page(c, FULL, H)
    plus, minus = sides(AMAZON)
    a, b = pair(c, 3.75, 1.0, 1.35, plus, minus, 12.5, least=0.33)
    missing(c, 2.34, 3.69, a, b, ("0.056 lacks.", "Potassium?"))
    words(c, 3.75, 0.2, "Amazon at Óbidos, mmol of charge in a litre")
    s = [r for r in rows("E2/epa-ponds/extract/ponds.csv") if r["pond"] == "Mud Pond" and r["date"] < "1988"]
    mean = lambda k: float(np.mean([float(r[k]) for r in s if r[k]]))
    mud = [[(i, mean(k)) for i, k in side] for side in ((("Ca", "ca_ueq_l"), ("Mg", "mg_ueq_l"), ("Na", "na_ueq_l"), ("K", "k_ueq_l")), (("SO4", "so4_ueq_l"), ("Cl", "cl_ueq_l")))]
    a, b = pair(c, 10.45, 1.0, 1.35, *mud, 0.0293, least=0.33)
    missing(c, 9.04, 10.39, a, b, ("25 lacks.", "H⁺, pH 4.70"), up=0.32)
    words(c, 10.45, 0.2, "Mud Pond, µmol of charge in a litre")
    c.segment((6.85, 0.6), (6.85, 7.0), color="light", width=1.0)
    words(c, 3.75, 7.3, "a row that nobody filled in")
    words(c, 10.45, 7.3, "a row that nobody had thought of")
