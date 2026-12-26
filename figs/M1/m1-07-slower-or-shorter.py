"""M1, Chapter 7: slower or shorter."""

from _m1_07 import page, sheet

from chb.figlib import FULL, figure


H = 1.75


@figure("m1-07-slower-or-shorter", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with four rows. A thiol leaves the speed as it is and makes shorter chains. An inhibitor makes a pause. A retarder makes it slower and shorter. More initiator makes it "
            "faster and shorter.")
def slower(c):
    page(c, FULL, H)
    rows = (("what is added", "what the electron does", "speed", "length"), ("a thiol", "moves on and starts a new chain", "the same", "shorter"),
            ("an inhibitor", "goes to sleep", "a pause", "none in the pause"), ("a retarder", "goes to sleep now and then", "slower", "shorter"),
            ("more initiator", "there are more of them", "faster", "shorter"))
    sheet(c, 0.2, 4.2, (2.6, 5.4, 2.4, 2.8), rows, high=0.76, left=2)
