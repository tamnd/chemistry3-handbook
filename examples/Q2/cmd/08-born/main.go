// The ball of Born: a chloride ion in six liquids, and five ions in water beside two published tables.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/born"
)

// Water at 25 degrees Celsius.
const water = 78.4

// The radius is that of the ion in a crystal with six neighbours, in pm (Shannon). The two gains are the
// tables of Schmid and of Marcus as Joung and Cheatham print them, in kcal/mol, from 1 mol/L to 1 mol/L.
var ions = []struct {
	Name                   string
	Radius, Schmid, Marcus float64
}{
	{"Li+", 76, -113.8, -113.5},
	{"Na+", 102, -88.7, -87.2},
	{"K+", 138, -71.2, -70.5},
	{"F-", 133, -119.7, -111.1},
	{"Cl-", 181, -89.1, -81.3},
}

func main() {
	fmt.Println("A chloride ion, 181 pm, in kJ/mol")
	for _, eps := range []float64{1, 2, 5, 10, 20, water} {
		fmt.Printf("eps %5.1f %8.1f\n", eps, born.Gain(-1, 181, eps))
	}
	fmt.Println()
	table()
}

// region table
func table() {
	fmt.Println("ion   crystal    ball       published     fits")
	for _, ion := range ions {
		first, second := 4.184*ion.Schmid, 4.184*ion.Marcus
		ball := born.Gain(1, ion.Radius, water)
		fits := born.Radius(1, (first+second)/2, water)
		fmt.Printf("%-4s %5.0f pm %7.1f  %6.1f  %6.1f  %4.0f pm\n",
			ion.Name, ion.Radius, ball, first, second, fits)
	}
}

// endregion
