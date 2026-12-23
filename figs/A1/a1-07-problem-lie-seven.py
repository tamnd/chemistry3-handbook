"""A1, Chapter 7, fig:edt-lie. A page from a notebook with two volumes, one remark and three sentences. The second sentence is the wrong one."""

from _a1_07 import STRUT, page

from chb.figlib import FULL, figure

PEN = "#1E3A8A"
assert f"{10.80 * 0.0100 / 50 * 1000:.2f}" == "2.16" and f"{11.65 * 0.0100 / 50 * 1000:.2f}" == "2.33"
LINES = ("Water: 50.00 mL each time. EDTA: 0.0100 mol/L.", "pH 10:  10.80 mL   (stood over lunch, white veil on the glass)", "pH 12:  11.65 mL   (fresh)", "magnesium = 10.80 $-$ 11.65 = $-$0.85 mL ?", "",
         "1. At pH 12 magnesium is a solid and takes no EDTA.", "2. At pH 12 more EDTA is Y$^{4-}$, so each calcium ion takes more of it.", "3. The volume at pH 10 counts calcium and magnesium.")


@figure("a1-07-problem-lie-seven", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A lined page. At pH 10 10.80 mL, with the remark: stood over lunch, white veil on the glass. At pH 12 11.65 mL, fresh. Magnesium: minus 0.85 mL, with a question mark. Three sentences: 1, at pH 12 magnesium is a solid and takes no EDTA. "
            "2, at pH 12 more EDTA is Y4-, so each calcium ion takes more of it. 3, the volume at pH 10 counts calcium and magnesium.")
def lie(c):
    page(c, FULL, 2.75)
    c.polygon([(0.1, 0.1), (13.36, 0.1), (13.36, 6.85), (0.1, 6.85)], fill="#FFFDF5", color="#B8B2A0", width=0.9)
    for k, words in enumerate(LINES):
        y = 6.05 - 0.78 * k
        c.segment((0.1, y - 0.34), (13.36, y - 0.34), color="#CFDDEA", width=0.7)
        if words:
            c.text((1.2, y), STRUT + words, pos="right", color=PEN, gap=0)
    c.segment((0.95, 0.1), (0.95, 6.85), color="#E29A9A", width=0.8)
