// Package hunt has eight copies of the parser with one mistake each, and the two lists of tests for them.
package hunt

// region lists
// Case is one test: a formula, and its atoms as a person counted them.
type Case struct {
	Text string
	Want map[string]int
}

// Good has the formulas that each copy must read. Write your own below the first one.
var Good = []Case{
	{"H2O", map[string]int{"H": 2, "O": 1}},
}

// Bad has the texts that each copy must refuse.
var Bad = []string{}

// endregion
