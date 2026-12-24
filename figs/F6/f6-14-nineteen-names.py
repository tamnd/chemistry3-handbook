"""F6, Chapter 14, fig:wim-nineteen. The nineteen who signed the petition of 1904, and which of them are known to have become fellows."""

from _f6_14 import FULL, GREY, dot, figure, page, say

NAMES = ("Lucy Boole", "Katherine Alice Burke*", "Clare de Brereton Evans", "Elizabeth Eleanor Field", "Emily Fortey", "Ida Freund", "Mildred Gostling (Mills)", "Hilda Hartle", "Edith Humphrey*", "Dorothy Marshall",
         "Margaret Seward (McKillop)", "Ida Smedley (Maclean)*", "Alice Emily Smith", "Millicent Taylor*", "M. Beatrice Thomas*", "Grace Toynbee (Frankland)", "Martha Whiteley*", "Sibyl Widdows*",
         "Katherine Isabella Williams")


@figure("f6-14-nineteen-names", size=(FULL, 1.6), aspect="auto", kind="story",
        alt="Nineteen names in three columns: " + ", ".join(n.replace("*", ", later a fellow") for n in NAMES) + ".")
def nineteen(c):
    page(c, FULL, 1.6)
    for k, name in enumerate(NAMES):
        x, y = (0.4, 4.4, 9.05)[k // 7], 3.75 - 0.46 * (k % 7)
        if name.endswith("*"):
            dot(c, x, y, r=0.1)
        else:
            c.circle((x, y), 0.1, color=GREY, fill="white", width=0.9)
        say(c, x + 0.25, y, name.rstrip("*"), pos="right")
    dot(c, 0.4, 0.3, r=0.1)
    say(c, 0.65, 0.3, "known to have become a fellow of the society", pos="right", color=GREY)
