"""I2, Chapter 1, fig:wer-summary. The same questions, two answers, and what was measured."""

from _i2_01 import bracket_ions, f, loose, page, readings, value

from chb.figlib import FULL, figure
from chb.figlib import table as tb


@figure("i2-01-summary-two-theories", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="A table with the columns question, the chain, the bracket, and measured. How many chloride "
            "the silver finds in yellow, purple and green: 3, 2, 1 for both and in the measurement. Ions of the purple bromide: 3 and 3, "
            "257.6. Ions of the salt with three ammonia and three nitrite: 2 or 3, none, 7.43. Where the ammonia is: in a row, on the metal, on the metal. "
            "Neighbours of cobalt: three, six, six in the crystal. The last three rows are marked: here they disagree.")
def summary_two_theories(c):
    page(c, FULL, 2.4)
    assert [loose((1, 1, 4)), loose((0, 1, 4)), loose((0, 0, 4))] == [3, 2, 1] == [bracket_ions(3, 3, n) - 1 for n in (6, 5, 4)]
    third, purple = value("Hexaminkobaltnitrit", 500), value("Bromopurpureokobaltbromid")
    rows = [["Free chloride: yellow, purple, green", "3, 2, 1", "3, 2, 1", "3, 2, 1"],
            [f"Ions of {f('[CoBr(NH3)5]Br2')}", "3", "3", f"{purple:.1f}, so 3"],
            [f"Ions of {f('[Co(NO2)3(NH3)3]')}", "2 or 3", "none", f"{third:.2f}, so none"],
            ["Where is the ammonia?", "in a row", "on the metal", "on the metal"],
            ["Neighbours of the metal", "3", "6", "6, in a crystal"]]
    assert readings()
    t = tb.Table(c, rows, head=["the question", "the chain", "the bracket", "measured"], height=0.92, widths=[5.1, 2.6, 2.3, 3.1], at=(0.2, 5.9),
                 align=["left", "center", "center", "center"])
    t.tint(row=(2, 4), color="#B45309", k=0.82)
