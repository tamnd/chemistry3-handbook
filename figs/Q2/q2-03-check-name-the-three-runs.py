"""Q2, Chapter 3, fig:bas-check-runs. Six runs for two methanol molecules, for the check question."""
from _q2_03 import FULL, figure, page, printed


@figure("q2-03-check-name-the-three-runs", size=(FULL * 0.8, 2.1), kind="drawing",
        alt="A table of six runs for two methanol molecules A and B. Run 1: nuclei of A and B, functions of A and B. Run 2: A, A. Run 3: A, A and B. Run 4: B, B. Run 5: B, A and B. Run 6: nuclei of A, functions of B.")
def runs(c):
    page(c, FULL * 0.8, 2.1)
    body = [("1", "A and B", "A and B"), ("2", "A", "A"), ("3", "A", "A and B"), ("4", "B", "B"), ("5", "B", "A and B"), ("6", "A", "B")]
    printed(c, 0.1, 5.2, (1.4, 4.4, 4.4), ("run", "nuclei and electrons of", "functions of"), body, step=0.7, left=())
