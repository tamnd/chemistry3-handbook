"""F2, Chapter 1, fig:rsk-problem-two-sheets. Problem: two sheets for one task. One of them could be followed by a stranger."""

from _f2_01 import sheet, words

from chb.figlib import FULL, figure


@figure("f2-01-problem-two-sheets", size=(FULL, 3.2), kind="drawing",
        alt="Two sheets for taking a cake out of the oven. Sheet A, near: two children. Hot things. It can happen. Be careful, watch out, do it right. Tell somebody. Stop: if it gets dangerous. "
            "Sheet B, near: empty. A tin of 180 °C, 2 kg, heavy on one side. The tin slips: sometimes, a burn on the arm. A free place on a board beside the oven, before the door is "
            "opened; both gloves on, both dry. A burn goes under cool running water for 20 minutes. Stop: a glove is wet.")
def two_sheets(c):
    c.view(0, 13.4, 0, 8.1)
    kw = {"label": 2.62, "step": 0.37, "short": True}
    words(c, 0.2, 7.75, r"\textbf{A}", size="normalsize")
    words(c, 0.2, 3.9, r"\textbf{B}", size="normalsize")
    for top, near, rows in ((8.05, "two children", [("R", ["Hot things."]), ("A", ["It can happen."]), ("M", ["Be careful. Watch out. Do it right."]), ("P", ["Tell somebody."]),
                                                    ("S", ["If it gets dangerous."])]),
                            (4.2, "", [("R", ["a tin of 180 °C, 2 kg, heavy on one side"]), ("A", ["The tin slips: sometimes, a burn on the arm."]),
                                        ("M", ["A place is free beside the oven before the door is opened.", "Both gloves are on, and both are dry."]),
                                        ("P", ["A burn goes under cool running water for 20 minutes."]), ("S", ["A glove is wet."])])):
        sheet(c, 0.55, 13.3, top, [(0.15, "task", "cake out of the oven"), (5.4, "who", "a guest"), (8.6, "near", near)], rows, **kw)
