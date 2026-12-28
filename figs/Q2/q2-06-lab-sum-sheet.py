"""Q2, Chapter 6, fig:ens-lab-sheet. The empty sheet of the paper lab, with the inputs of the two gases."""

from _q2_06 import FLY, FULL, SHAKE, TURN, figure, num, page, table

H = 2.75
SEVEN = (12.472, 108.86, 207.22)
assert abs(1.5 * num.R - SEVEN[0]) < 5e-4 and abs(num.flight(1.0) - SEVEN[1]) < 0.005 and abs(num.ROOM / num.HC_K - SEVEN[2]) < 0.005


@figure("q2-06-lab-sum-sheet", size=(FULL, H), kind="drawing",
        alt="An empty sheet with seven lines for nitrogen and for carbon monoxide. 1: logarithm of the mass. 2: 12.472 times line 1 plus 108.86. 3: 207.22 divided by s times B. 4: 8.3145 times the logarithm of line 3 plus 1. "
            "5: the wave divided by 207.22. 6: the shaking from line 5. 7: the sum of lines 2, 4 and 6. The spaces for the numbers are empty.")
def f(c):
    page(c, H)
    rows = [("1", r"$\ln$ of the mass in u"), ("2", r"$S_\mathrm{fly} = 12.472\times\mathrm{line\ 1} + 108.86$"), ("3", r"$207.22/(s\,B)$, with $B$ in cm$^{-1}$"),
            ("4", r"$S_\mathrm{turn} = 8.3145\times(\ln$ of line 3 $+\ 1)$"), ("5", r"$x$ = wave$\,/\,207.22$"), ("6", r"$S_\mathrm{shake}$ from $x$"), ("7", "sum of the lines 2, 4 and 6")]
    table(c, 0.2, 6.75, (0.7, 7.4, 2.4, 2.5), ("", "line", "nitrogen", "CO"), [(a, b, r"$\ldots\ldots\ldots$", r"$\ldots\ldots\ldots$") for a, b in rows], height=0.78, left=2,
          colours={(1, 1): FLY, (3, 1): TURN, (5, 1): SHAKE})
