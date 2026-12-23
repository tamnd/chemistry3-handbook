"""O1, Chapter 1, fig:car-which-lasts. Four chains for a check question. The figure does not tell which one lasts."""

from _o1_01 import GREY, STRUT, page

from chb.figlib import FULL, figure, molecules

CHAINS = (("a", (("Si", 3), ("Si", 2), ("Si", 2), ("Si", 3))), ("b", (("N", 2), ("N", 1), ("N", 1), ("N", 2))),
          ("c", (("C", 3), ("C", 2), ("C", 2), ("C", 2), ("C", 3))), ("d", (("O", 1), ("O", 0), ("O", 1))))
VALENCE = {"Si": 4, "N": 3, "C": 4, "O": 2}


@figure("o1-01-check-which-chain-lasts", size=(FULL, 1.3), aspect="auto", kind="drawing",
        alt="Four chains. a: SiH3, SiH2, SiH2, SiH3. b: NH2, NH, NH, NH2. c: CH3, CH2, CH2, CH2, CH3. d: OH, O, OH.")
def which(c):
    page(c, FULL, 1.3)
    for k, (mark, chain) in enumerate(CHAINS):
        x, y = 0.12 + 6.72 * (k % 2), 2.45 - 1.6 * (k // 2)
        c.rounded_rect(x, y - 0.62, x + 6.5, y + 0.62, 0.12, color="light", width=0.9)
        c.text((x + 0.35, y), STRUT + rf"\textbf{{{mark}}}", color=GREY)
        n = len(chain)
        step = 1.16
        x0 = x + 3.45 - step * (n - 1) / 2
        for j, (s, h) in enumerate(chain):
            assert h + (1 if j in (0, n - 1) else 2) == VALENCE[s]
            hs = "" if h == 0 else r"\mathrm{H}" if h == 1 else rf"\mathrm{{H}}_{{{h}}}"
            tex = rf"$\mathrm{{{s}}}{hs}$" if j else rf"${hs}\mathrm{{{s}}}$"
            c.text((x0 + step * j, y), tex)
            if j:
                w = 0.33 if s != "Si" else 0.4
                c.segment((x0 + step * (j - 1) + w, y), (x0 + step * j - w, y), width=1.1)
    assert molecules.BOND
