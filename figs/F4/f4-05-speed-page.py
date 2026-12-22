"""F4, Chapter 5, fig:ske-speed. Twelve empty fields with condensed formulas, one minute for each."""

from _f4_skel import MARK, page

from chb.figlib import FULL, figure

TWELVE = (r"\mathrm{CH_3CH_2CH_3}", r"\mathrm{CH_3CH_2OH}", r"\mathrm{(CH_3)_2CHOH}", r"\mathrm{CH_3COCH_3}",
          r"\mathrm{CH_3COOH}", r"\mathrm{(CH_3)_3CCH_3}", r"\mathrm{CH_2{=}CHCH_3}", r"\mathrm{CH_3OCH_3}",
          r"\mathrm{HOCH_2CH_2OH}", r"\mathrm{(CH_3)_2NH}", r"\mathrm{CH_3CONH_2}", r"\mathrm{C_6H_5OCH_3}")


@figure("f4-05-speed-page", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Twelve empty fields with a formula under each: CH3CH2CH3, CH3CH2OH, (CH3)2CHOH, CH3COCH3, CH3COOH, (CH3)3CCH3, CH2=CHCH3, CH3OCH3, "
            "HOCH2CH2OH, (CH3)2NH, CH3CONH2, C6H5OCH3.")
def speed_page(c):
    page(c, FULL, 2.9)
    for k, tex in enumerate(TWELVE):
        x, y = 0.1 + 3.35 * (k % 4), 4.95 - 2.42 * (k // 4)
        c.rounded_rect(x, y + 0.5, x + 3.15, y + 2.3, 0.1, color="muted", width=0.8)
        c.text((x + 0.28, y + 2.0), rf"\strut {k + 1}", color=MARK)
        c.label((x + 1.58, y + 0.18), tex, pos="center")
