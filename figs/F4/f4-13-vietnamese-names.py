"""F4, Chapter 13, fig:wor-vietnamese. The thirteen elements that keep a Vietnamese name, and one salt with two names."""

from _f4_world import COUNT, MARK, STRUT, page, tag, tint

from chb.figlib import FULL, figure

ROWS = (("Au", "vàng"), ("Ag", "bạc"), ("Cu", "đồng"), ("Pb", "chì"), ("Fe", "sắt"), ("Al", "nhôm"), ("Zn", "kẽm"), ("Sn", "thiếc"), ("N", "nitơ"),
        ("Na", "natri"), ("K", "kali"), ("Hg", "thuỷ ngân"), ("S", "lưu huỳnh"))
assert len(ROWS) == 13


@figure("f4-13-vietnamese-names", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Thirteen boxes with a symbol and a Vietnamese word: Au, Ag, Cu, Pb, Fe, Al, Zn, Sn, N, Na, K, Hg and S. Below, NaCl with two "
            "names: natri clorua, the older name, and sodium chloride, the name in schools since the programme of 2018.")
def vietnamese_names(c):
    page(c, FULL, 2.0)
    x, y = 0.05, 3.45
    for k, (symbol, name) in enumerate(ROWS):
        if k == 7:
            x, y = 0.05, 1.9
        w = 1.8 if k < 7 else (2.55 if len(name) > 7 else 1.62)
        c.rounded_rect(x, y, x + w, y + 1.4, 0.08, fill=tint(MARK, 0.9), color=MARK, width=0.8)
        c.text((x + w / 2, y + 0.98), STRUT + rf"\textbf{{{symbol}}}", size="large")
        c.text((x + w / 2, y + 0.36), STRUT + name, color=MARK)
        x += w + 0.12
    c.label((0.9, 0.85), r"\mathrm{NaCl}", pos="center", size="Large")
    tag(c, 2.2, 0.6, "natri clorua", 2.9, COUNT, note="before")
    c.arrow((5.4, 0.9), (6.2, 0.9), color="muted")
    tag(c, 6.5, 0.6, "sodium chloride", 3.3, MARK, note="in schools, programme of 2018")
