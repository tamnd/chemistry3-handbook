"""F4, Chapter 12, fig:smi-prussian. Prussian blue on two web pages: two ways to place the charges, two keys, one CAS number."""

from _f4_12 import MARK, MINUS, mono, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
BLUE = "#1F3A6E"
# the charges are those of the InChI on each page: /q18*-1;3*+2;4*+3 and /q18*;3*-4;4*+3
PAGES = (("PubChem", ((18, "CN", -1), (3, "Fe", 2), (4, "Fe", 3)), "DCYOBGZUOMKFPA-UHFFFAOYSA-N", 0.3),
         ("Wikipedia", ((18, "CN", 0), (3, "Fe", -4), (4, "Fe", 3)), "DNMNDNSFJMUUFM-UHFFFAOYSA-N", 6.93))


def sign(q):
    return "" if not q else "^{" + (str(abs(q)) if abs(q) > 1 else "") + ("+" if q > 0 else "-") + "}"


@figure("f4-12-prussian-blue-two-keys", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two cards for the pigment Prussian blue. The card of PubChem counts 18 cyanide ions, three iron ions with two plus charges and four with three, and has the key "
            "DCYOBGZUOMKFPA-UHFFFAOYSA-N. The card of Wikipedia counts 18 cyanide groups without a charge, three iron atoms with four minus charges and four with three plus "
            "charges, and has the key DNMNDNSFJMUUFM-UHFFFAOYSA-N. The CAS number 14038-43-8 is the same.")
def two_pages(c):
    page(c, FULL, 2.5)
    for name, ions, key, x in PAGES:
        assert sum(n * q for n, _, q in ions) == 0
        w, mid = 6.23, x + 6.23 / 2
        c.rounded_rect(x, 0.25, x + w, 6.05, 0.1, fill="white", color="muted", width=1.0)
        c.rounded_rect(x, 5.35, x + w, 6.05, 0.1, fill="light", color="muted", width=1.0)
        c.text((mid, 5.7), rf"\strut {name}")
        c.polygon([(x + 0.3, 4.15), (x + 1.1, 4.15), (x + 1.1, 4.95), (x + 0.3, 4.95)], fill=BLUE, color="ink", width=0.7)
        for i, (n, kind, q) in enumerate(ions):
            u = x + 1.95 + 1.6 * i
            c.label((u, 4.55), rf"{n}\,\mathrm{{{kind}}}{sign(q)}", pos="center", color=MINUS if kind == "CN" else "ink")
            if i:
                c.label((u - 0.8, 4.55), "+", pos="center", color="muted")
        c.rounded_rect(x + 0.3, 2.2, x + w - 0.3, 3.65, 0.07, fill=tint(MARK, 0.86), color=MARK, width=1.0)
        c.text((mid, 3.22), mono(key[:15]))
        c.text((mid, 2.62), mono(key[15:]))
        c.text((mid, 1.35), r"\strut CAS " + mono("14038-43-8"))
        c.text((mid, 0.75), r"\strut the same on both pages", color="mutedtext")
