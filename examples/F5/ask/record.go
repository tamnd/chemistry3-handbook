package ask

import (
	"encoding/json"
	"fmt"
	"math"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
)

// region record
// Record is one record of the practice server.
type Record struct {
	Number, Name, Formula string
	Mass                  float64 // the molar mass
	Unit                  string
	Source, Date, Licence string
}

// Read turns the text of an answer into a record.
func Read(answer []byte) (Record, error) {
	var r Record
	err := json.Unmarshal(answer, &r)
	if err != nil {
		return r, fmt.Errorf("expected a record in JSON, and the answer begins with %q",
			first(answer))
	}
	return r, nil
}

// endregion

// first gives the first 15 characters of an answer, for a message.
func first(answer []byte) string {
	signs := []rune(string(answer))
	if len(signs) > 15 {
		signs = signs[:15]
	}
	return string(signs)
}

// region check
// Check looks at a record in three ways that need no second source.
func (r Record) Check() error {
	if r.Source == "" || r.Unit != "g/mol" {
		return fmt.Errorf("%s: source %q and unit %q; expected a source and g/mol",
			r.Name, r.Source, r.Unit)
	}
	err := CheckNumber(r.Number)
	if err != nil {
		return err
	}
	atoms, err := formula.Parse(r.Formula)
	if err != nil {
		return err
	}
	mass, err := formula.Mass(atoms)
	if err == nil && math.Abs(mass-r.Mass) > 0.01 {
		err = fmt.Errorf("%s: the record says %.3f g/mol, and the formula %s gives %.3f",
			r.Name, r.Mass, r.Formula, mass)
	}
	return err
}

// endregion

// region cell
// Field gives the number that stands behind a name in a crystal file.
func Field(file, name string) (float64, error) {
	for _, line := range strings.Split(file, "\n") {
		words := strings.Fields(line)
		if len(words) == 2 && words[0] == name {
			value, _, _ := strings.Cut(words[1], "(") // 4.506(2) becomes 4.506
			return strconv.ParseFloat(value, 64)
		}
	}
	return 0, fmt.Errorf("found no line %s with one value", name)
}

// Density gives g/cm³ from the units in the cell, their molar mass in g/mol,
// and the volume in Å³.
func Density(units, mass, volume float64) float64 {
	return units * mass / (0.602214076 * volume)
}

// endregion
