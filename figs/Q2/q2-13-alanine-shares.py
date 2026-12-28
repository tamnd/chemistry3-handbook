"""Q2, Chapter 13, fig:aga-shares. The shares of the families of alanine at 298 K by five lists. Data: data/Q2/alanine-shapes."""
from _q2_13 import FAMILIES, FORCE, FULL, HYBRID, INK, SHAPES, WAVE, above, alanine, bar, family, figure, gibbs, lines, num, page, shares, study_shares

FIELD = {r["shape"]: float(r["MMFF94_kJ_mol"]) for r in alanine("cheap")}
LISTS = (("MMFF94, $E$", FORCE, shares((family(n), FIELD[n]) for n, _, _ in SHAPES)),
         ("GFN2-xTB", "#0F766E", shares((family(n), e) for n, e in above("GFN2_G298_Eh", "cheap").items())),
         ("B3LYP-D4", HYBRID, shares((family(n), e) for n, e in gibbs("B3LYP_D4_def2_TZVP_Eh").items())),
         ("MP2", WAVE, shares((family(n), e) for n, e in gibbs("MP2_def2_TZVP_Eh").items())),
         ("study of 2023", INK, study_shares()))
for row, want in ((4, (49.7, 28.7, 6.7, 11.6, 3.3, 0.0)), (1, (78.4, 1.0, 9.6, 8.7, 2.3, 0.0))):    # the table of Chapter 7
    assert all(abs(100 * LISTS[row][2][k] - v) < 0.11 for k, v in zip(FAMILIES, want)), LISTS[row]
for name, _, s in LISTS:
    print(name, {k: round(100 * v, 1) for k, v in s.items()})


@figure("q2-13-alanine-shares", size=(FULL, 3.1), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.1)
    for j, k in enumerate(FAMILIES):
        lines(c, 4.0 + 1.75 * j, 7.35, "far side" if k == "far" else k, size="footnotesize")
    for i, (name, col, s) in enumerate(LISTS):
        y = 5.75 - 1.32 * i
        lines(c, 0.15, y + 0.42, name, pos="right", color=col, size="footnotesize")
        c.segment((3.2, y), (13.3, y), color="light", width=0.7)
        for j, k in enumerate(FAMILIES):
            x = 4.0 + 1.75 * j
            h = 0.95 * s[k]
            if h > 0.004:
                bar(c, x - 0.62, y, x - 0.02, y + h, col, k=0.45)
            lines(c, x + 0.36, y + 0.24, num(100 * s[k], 0) if s[k] >= 0.005 else "0", color=col if s[k] >= 0.005 else "muted", size="footnotesize")
