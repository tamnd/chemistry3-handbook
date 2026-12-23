"""E1, Chapter 13, fig:cla-front-and-back. One invented pack from both sides, with the two authors under it."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, front, note
from _e1_label import pack

from chb.figlib import FULL, figure


@figure("e1-13-front-and-back", size=(FULL, 3.0), kind="drawing",
        alt="Left, the front of a tube with the name Cloud, face cream, and the large words with real honey. Right, its back: content 50 "
            "millilitres, a list of ingredients that begins with Aqua, Glycerin, a time of 12 months after opening, a warning, an address and "
            "a batch number. Under the front: the maker chose this. Under the back: a law asks for this.")
def sides(c):
    page(c, FULL, 3.0)
    front(c, 0.3, 1.35, 4.2, 5.4, "Cloud, face cream", ("with real", "honey"), FRONT, "tube")
    pack(c, 6.0, 1.35, 7.2, 5.4, "Cloud, face cream", ("Aqua, Glycerin, Caprylic/Capric", "Triglyceride, Cetearyl Alcohol, ...", r"Content: 50 mL \quad Batch: 0417 B",
         "After opening: 12 months", "Do not put into the eyes.", "Cloud Works, 1 Example Street", "Use: on the clean face, twice a day"),
         BACK_SIDE, kind="tube")
    c.arrow((4.75, 4.0), (5.75, 4.0), width=1.2)
    note(c, 2.4, 0.4, "the maker chose this", "center", FRONT)
    note(c, 9.6, 0.4, "a law asks for this", "center", BACK_SIDE)
