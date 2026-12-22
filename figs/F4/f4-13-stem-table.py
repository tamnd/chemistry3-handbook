"""F4, Chapter 13, fig:wor-stems. Eight stems of medicines, each with one medicine. The moving form is interactive/stem-reader."""

from _f4_world import MARK, STEMS, STRUT, page, tint

from chb.figlib import FULL, figure


@figure("f4-13-stem-table", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Eight cards. -olol: beta blocker, for the heart, atenolol. -pril: lowers the blood pressure, captopril. -sartan: lowers it "
            "in another way, losartan. -vastatin: lowers cholesterol, simvastatin. -prazole: less acid in the stomach, omeprazole. "
            "-cillin: antibiotic, against bacteria, amoxicillin. -vir: acts against a virus, aciclovir. -caine: makes one place numb, procaine.")
def stem_table(c):
    page(c, FULL, 2.3)
    w, h = 6.55, 1.25
    for i, (stem, what, medicine) in enumerate(STEMS):
        x, y = 0.1 + (w + 0.16) * (i // 4), 4.5 - 1.4 * (i % 4)
        c.rounded_rect(x, y, x + w, y + h, 0.1, width=0.8, fill="white", color="muted")
        c.rounded_rect(x, y, x + 1.75, y + h, 0.1, width=0.8, fill=tint(MARK, 0.84), color=MARK)
        c.text((x + 0.875, y + h / 2), STRUT + r"\textbf{-" + stem + "}", color=MARK)
        c.text((x + 1.95, y + 0.86), STRUT + what, pos="right", gap=0)
        front = medicine[:-len(stem)]
        c.text((x + 1.95, y + 0.36), STRUT + front + r"\underline{" + stem + "}", pos="right", gap=0)
