"""F5, Tables, fig:f5-one-page-of-go. Thirteen lines of Go, what each one does, and the chapter in which it comes first."""

from _f5_00 import CHOSEN, RAW, STRUT, W, page, tint
from _f5_01 import PITCH, row

from chb.figlib import FULL, figure

ROWS = [('name := "H2O"', "a box with a name, and a text in it", 1),
        ("mass := 2*1.008 + 15.999", "computes, and keeps what comes out", 1),
        ('fmt.Println(name, mass, "g/mol")', "prints, with a gap between the things", 1),
        ('fmt.Printf("%.3f g/mol", mass)', "prints with three digits after the point", 1),
        ("for i := 0; i < 3; i++ {", "round and round, with i = 0, 1, 2", 1),
        ("for _, name := range Symbols {", "one round for each entry of a list", 1),
        ("if err != nil {", "only if something went wrong", 1),
        ("total := map[string]int{}", "a table: a name gives a number", 1),
        ('pieces = append(pieces, "Ca")', "puts one more at the end of a list", 1),
        ("func Mass(text string) float64 {", "a machine: a text in, a number out", 1),
        ("func TestWater(t *testing.T) {", r"a test; \texttt{go test} finds it by its name", 2),
        ("type Peak struct {", "several boxes with one name for all", 2),
        ("file, err := os.Open(path)", "opens a file, and says if it could", 3),
        ("x, err := strconv.ParseFloat(s, 64)", "makes a number from a text", 3)]
H = 0.52


@figure("f5-00-one-page-of-go", size=(FULL, 2.95), aspect="auto", kind="map",
        alt="A table with fourteen lines of Go, a few words on each, and a chapter number. " + " ".join(f"{a} : {b.replace(chr(92) + 'texttt{go test}', 'go test')} ({n})." for a, b, n in ROWS))
def go(c):
    page(c, FULL, 2.95)
    for k, (line, words, n) in enumerate(ROWS):
        y = 7.13 - H * k
        assert 0.2 + len(line) * PITCH < 7.0, line
        if k % 2 == 0:
            c.polygon([(0.05, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.05, y + H / 2)], fill=tint(CHOSEN, 0.94), color=None)
        row(c, 0.15, y, line, size="small")
        c.text((7.1, y), STRUT + words, pos="right", size="small", gap=0)
        c.text((13.1, y), STRUT + str(n), size="small", color=RAW)
