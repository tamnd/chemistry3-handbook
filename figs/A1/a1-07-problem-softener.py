"""A1, Chapter 7, fig:edt-softener. The plus ions in front of a softener and an empty box behind it. One ion for 0.1 mmol/L."""

from _a1_07 import softener

from chb.figlib import FULL, figure


@figure("a1-07-problem-softener", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="Two boxes with a softener between them. In front of it 16 calcium ions and 9 magnesium ions, 50 plus charges. The box behind it is empty.")
def problem(c):
    softener(c, answer=False)
