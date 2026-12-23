"""A1, Chapter 14, fig:qua-check-tests. Three letters to a laboratory about a method that was used too early. They are invented."""

from _a1_14 import letter, page, words

from chb.figlib import FULL, figure


@figure("a1-14-check-which-test", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three letters. The first: you wrote no lead in the toy, another laboratory found a little; how little can you see? The second: your results are 3 percent lower on hot days and with the new "
            "assistant, and the instrument has eleven certificates. The third: we added 50 mg to our juice, and you found 35 mg more than before.")
def letters(c):
    page(c, FULL, 2.35)
    text = (("1", ("You wrote: no lead.", "Another laboratory", "found some, and they", "say it is little.", "How little must it be,", "so that you miss it?")),
            ("2", ("On hot days your", "results are 3 \\% lower,", "and with your new", "assistant as well.", "And your instrument", "has 11 certificates!")),
            ("3", ("We added 50 mg", "of vitamin C to one", "half of our juice.", "You found 35 mg more", "in this half than in", "the other one.")))
    for k, (n, rows) in enumerate(text):
        x = 0.1 + 4.5 * k
        letter(c, x, 0.95, 4.25, 4.85, rows, head="Dear laboratory,", step=0.55)
        words(c, (x + 2.1, 0.45), r"\textbf{" + n + "}")
