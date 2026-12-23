package hunt

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/a"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/b"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/c"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/d"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/e"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/f"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/g"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/h"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/mine"
	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt/right"
)

// Copy is one parser with its name.
type Copy struct {
	Name  string
	Parse func(string) (map[string]int, error)
}

// Copies has the right parser, the eight copies with one mistake each, and the ninth, which is for you.
var Copies = []Copy{
	{"right", right.Parse},
	{"a", a.Parse}, {"b", b.Parse}, {"c", c.Parse}, {"d", d.Parse},
	{"e", e.Parse}, {"f", f.Parse}, {"g", g.Parse}, {"h", h.Parse},
	{"mine", mine.Parse},
}

// Good gives an empty text when a copy reads the formula as it must, and else what a red lamp says.
func (x Copy) Good(c Case) string {
	atoms, err := x.Parse(c.Text)
	if err != nil {
		return fmt.Sprintf("%s: %v", c.Text, err)
	}
	if fmt.Sprint(atoms) != fmt.Sprint(c.Want) {
		return fmt.Sprintf("%s: got %s, want %s", c.Text, say(atoms), say(c.Want))
	}
	return ""
}

// Bad gives an empty text when a copy refuses the text, and else what a red lamp says.
func (x Copy) Bad(text string) string {
	atoms, err := x.Parse(text)
	if err == nil {
		return fmt.Sprintf("%s: got %s, want an error", text, say(atoms))
	}
	return ""
}

// say writes the atoms and their mass.
func say(atoms map[string]int) string {
	mass, err := formula.Mass(atoms)
	if err != nil {
		return fmt.Sprintf("%v", atoms)
	}
	return fmt.Sprintf("%.3f g/mol with %v", mass, atoms)
}
