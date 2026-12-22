"""F4, Chapter 13, fig:wor-lead-sorted. The words for lead, sorted by ear into five families, and the 27 borders inside a family."""

from _f4_lead import lead_map

from chb.figlib import FULL, figure


@figure("f4-13-lead-sorted", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="The same rough map with five colours. Plomb and its family are in the south-west, in Romania and in Albania. Blei and bly "
            "are in the middle and the north. Olovo runs from Poland to Bulgaria. Svinets and its family are in the east and in Slovenia. "
            "Lead, lood and luaidhe are in the north-west. The Finnish, Estonian, Greek and Turkish boxes are white. 27 of the 61 lines "
            "are thick, because both ends have one colour.")
def lead_sorted(c):
    lead_map(c, True)
