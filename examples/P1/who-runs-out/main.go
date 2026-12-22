// Who runs out first? The table start, change and end of Section 3.3 of P1 for any reaction.
//
//	go run ./P1/who-runs-out N2 -1 4  H2 -3 6  NH3 2 0
//
// Each substance has its name, its coefficient and its amount at the start. The coefficient is negative for what the
// reaction uses and positive for what it makes. The amounts are all in one unit: molecules, mol or mmol.
package main

import (
	"fmt"
	"io"
	"math"
	"os"
	"strconv"
)

// region table
// table lets the reaction run as often as it can.
func table(start, coef []float64) (change, end []float64) {
	runs := math.Inf(1)
	for i, c := range coef {
		if c < 0 { // used, not made
			runs = min(runs, start[i]/-c)
		}
	}
	for i, c := range coef {
		change = append(change, c*runs)
		end = append(end, start[i]+c*runs)
	}
	return change, end
}

// endregion

// run reads name, coefficient and amount of each substance and prints the table.
func run(args []string, w io.Writer) error {
	var names []string
	var coef, start []float64
	used := false
	for ; len(args) >= 3; args = args[3:] {
		c, err := strconv.ParseFloat(args[1], 64)
		if err != nil || c == 0 || math.IsNaN(c) || math.IsInf(c, 0) {
			return fmt.Errorf("the coefficient of %s is %q, and a number that is not 0 must stand there", args[0], args[1])
		}
		n, err := strconv.ParseFloat(args[2], 64)
		if err != nil || !(n >= 0) || math.IsInf(n, 0) {
			return fmt.Errorf("the amount of %s is %q, and a number from 0 up must stand there", args[0], args[2])
		}
		names, coef, start = append(names, args[0]), append(coef, c), append(start, n)
		used = used || c < 0
	}
	if len(args) > 0 || !used {
		return fmt.Errorf("give name, coefficient and amount of each substance, as N2 -1 4 H2 -3 6 NH3 2 0")
	}
	change, end := table(start, coef)
	fmt.Fprintf(w, "%-8s", "")
	for _, s := range names {
		fmt.Fprintf(w, "%10s", s)
	}
	row(w, "\nstart", start)
	row(w, "\nchange", change)
	row(w, "\nend", end)
	fmt.Fprintln(w)
	return nil
}

func row(w io.Writer, name string, xs []float64) {
	fmt.Fprintf(w, "%-9s", name) // the line break in front counts as one
	for _, x := range xs {
		fmt.Fprintf(w, "%10.3f", math.Round(x*1000)/1000+0) // no -0.000
	}
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "who-runs-out:", err)
		os.Exit(2)
	}
}
