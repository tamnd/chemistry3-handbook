"""A1, Chapter 7, fig:edt-softener-answer. The box behind the softener has fifty sodium ions. One ion for 0.1 mmol/L."""

from _a1_07 import softener

from chb.figlib import FULL, figure


@figure("a1-07-answer-softener", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="Two boxes with a softener between them. In front of it 16 calcium ions and 9 magnesium ions, 50 plus charges. Behind it 50 sodium ions, 50 plus charges.")
def answer(c):
    softener(c, answer=True)
