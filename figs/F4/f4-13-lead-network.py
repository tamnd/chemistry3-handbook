"""F4, Chapter 13, fig:wor-lead-network. The words for lead in 34 countries, with a line for each border on land."""

from _f4_lead import PLACES, lead_map

from chb.figlib import FULL, figure


@figure("f4-13-lead-network", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A rough map of Europe with 34 boxes, one for each country, and 61 lines for the borders on land. Each box has the word for "
            "lead: " + ", ".join(f"{k} {v[2]}" for k, v in PLACES.items()) + ".")
def lead_network(c):
    lead_map(c, False)
