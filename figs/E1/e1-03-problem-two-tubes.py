"""E1, Chapter 3, fig:tee-exr-tubes. Two invented tubes that name their fluoride in percent of the compound."""

from _e1 import page
from _e1_03 import STRUT
from _e1_label import pack

from chb.figlib import FULL, figure


@figure("e1-03-problem-two-tubes", size=(FULL, 1.6), kind="drawing",
        alt="Two tubes. Tube A says: Contains Sodium Fluoride 0.24 percent. Tube B says: Contains Sodium Monofluorophosphate 0.76 percent.")
def tubes(c):
    page(c, FULL, 1.6)
    pack(c, 0.3, 0.6, 6.0, 2.9, "TUBE A", ("Contains:", "Sodium Fluoride 0.24 \\%"), "#0F6868", head="", kind="tube", marks=(1,))
    pack(c, 7.1, 0.6, 6.0, 2.9, "TUBE B", ("Contains: Sodium", "Monofluorophosphate 0.76 \\%"), "#B45309", head="", kind="tube", marks=(1,))
