"""O2, Chapter 4, fig:gri-problem-six. Six givers and six partners."""

from _o2 import page
from _o2_04 import field, plus, reagent, say, sk, tag

from chb.figlib import FULL, figure

H = 3.0
LINES = (("ethylmagnesium-bromide", "formaldehyde"), ("propylmagnesium-bromide", "ethanal"), ("methylmagnesium-bromide", "butanal"), ("propylmagnesium-bromide", "acetone"),
         ("ethylmagnesium-bromide", "propanal"), ("propylmagnesium-bromide", "butan-2-one"))


@figure("o2-04-problem-six-additions", size=(FULL, H), kind="drawing",
        alt="Six numbered lines. 1: ethyl reagent and methanal. 2: propyl reagent and ethanal. 3: methyl reagent and butanal. 4: propyl reagent and acetone. 5: ethyl reagent and propanal. "
            "6: propyl reagent and butan-2-one.")
def six(c):
    page(c, FULL, H)
    for k, (a, b) in enumerate(LINES):
        x, y = 0.05 + 6.75 * (k // 3), 5.15 - 2.5 * (k % 3)
        field(c, x, y, x + 6.6, y + 2.35)
        tag(c, str(k + 1), x + 0.35, y + 1.95)
        reagent(c, a, x + 2.15, y + 1.1, 0.62)
        plus(c, x + 4.05, y + 1.1)
        sk(c, b, x + 5.3, y + 1.1, 0.62)
