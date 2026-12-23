"""A1, Chapter 13, fig:ubg-check-u. A limit, a certificate and a notebook, for the check."""

import numpy as np
from _a1_13 import STRUT, W, page, sheet
from chb.figlib import FULL, figure

H = 1.75
READ = (12.28, 12.33, 12.30, 12.33)
assert (f"{np.mean(READ):.2f}", f"{np.std(READ, ddof=1):.3f}") == ("12.31", "0.024")


@figure("a1-13-check-which-u", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three papers. The box of a pipette: 10 mL plus or minus 0.03 mL. A certificate: 100.0 plus or minus 0.8 mg/L, k is 2. A notebook: 12.28, 12.33, 12.30 and 12.33 mL, mean 12.31 mL, s is 0.024 mL.")
def papers(c):
    page(c, FULL, H)
    wide = (W - 0.9) / 3
    for k, (head, lines) in enumerate((("the box of a pipette", (r"$10\ \mathrm{mL}$", r"$\pm\,0.03\ \mathrm{mL}$")),
                                       ("a certificate", (r"$100.0 \pm 0.8\ \mathrm{mg/L}$", "$k = 2$")),
                                       ("a notebook", ("$12.28,\\ 12.33,$", "$12.30,\\ 12.33\\ \\mathrm{mL}$", "mean 12.31 mL", "$s = 0.024\\ \\mathrm{mL}$")))):
        x = 0.15 + k * (wide + 0.3)
        sheet(c, x, 0.2, x + wide, 3.5, "#F4F7FA" if k == 0 else "#FFFEF7")
        c.text((x + wide / 2, 3.95), STRUT + head)
        n = len(lines)
        for i, t in enumerate(lines):
            c.text((x + wide / 2, 1.85 + (0.72 if n > 2 else 0.8) * ((n - 1) / 2 - i)), t if t.startswith("$") else STRUT + t)
