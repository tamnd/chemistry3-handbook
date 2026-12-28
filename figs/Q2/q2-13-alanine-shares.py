"""Q2, Chapter 13, fig:aga-shares. The shares of the families of alanine at 298 K by three lists. Data: data/Q2/alanine-shapes."""
from _q2_13 import CM, FAMILIES, FORCE, FULL, INK, above, alanine, bar, family, figure, lines, num, page, shares, study_shares

OF = {"I": "I", "IIm": "II, IIa", "II": "II, IIa", "IIIm": "III", "I'": "I′", "I'm": "I′", "III'": "III′", "III'm": "III′"}
REST = shares((OF.get(r["shape"], "far"), CM * float(r["E_ChS_cm1"])) for r in alanine("study") if r["G298_cm1"])
LISTS = (("study, $E$ at rest", FORCE, REST), ("study, $G$", INK, study_shares()), ("GFN2-xTB, $G$", "#0F766E", shares((family(n), e) for n, e in above("GFN2_G298_Eh", "cheap").items())))
WANT = ((34.3, 49.8, 4.3, 9.0, 2.5, 0.0), (49.7, 28.7, 6.7, 11.6, 3.4, 0.0), (78.4, 1.0, 9.6, 8.7, 2.3, 0.0))
for (name, _, s), want in zip(LISTS, WANT):
    assert all(abs(100 * s[k] - v) < 0.11 for k, v in zip(FAMILIES, want)), (name, s)


@figure("q2-13-alanine-shares", size=(FULL, 2.5), kind="graph",
        alt="Shares in percent of the families I, II with IIa, III, I prime, III prime and far side, in three rows of bars. Study with E at rest: 34, 50, 4, 9, 3, 0. Study with G at 298 K: 50, 29, 7, 12, 3, 0. GFN2-xTB with G: 78, 1, 10, 9, 2, 0.")
def chart(c):
    page(c, FULL, 2.5)
    for j, k in enumerate(FAMILIES):
        lines(c, 4.2 + 1.72 * j, 5.95, "far side" if k == "far" else k, size="footnotesize")
    for i, (name, col, s) in enumerate(LISTS):
        y = 3.95 - 1.8 * i
        lines(c, 0.15, y + 0.42, name, pos="right", color=col, size="footnotesize")
        c.segment((3.3, y), (13.3, y), color="light", width=0.7)
        for j, k in enumerate(FAMILIES):
            x, h = 4.2 + 1.72 * j, 2.0 * s[k]
            if h > 0.004:
                bar(c, x - 0.62, y, x - 0.02, y + h, col, k=0.45)
            lines(c, x + 0.36, y + 0.24, num(100 * s[k], 0) if s[k] >= 0.005 else "0", color=col if s[k] >= 0.005 else "muted", size="footnotesize")
