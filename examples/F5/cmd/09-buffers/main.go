// Command 09-buffers computes the pH of the buffers of Bates and Acree and prints it beside the measured pH.
package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/bottle"
)

func main() {
	path := "../data/P2/phosphate-buffers-nbs/extract/table-8.csv"
	if len(os.Args) > 1 {
		path = os.Args[1]
	}
	if err := run(path); err != nil {
		fmt.Println(err)
	}
}

func run(path string) error {
	text, err := os.ReadFile(path)
	if err != nil {
		return err
	}
	list := bottle.Only(bottle.Well(), []string{"H+", "PO4-3"})
	// Sodium and chloride only stand there. They count for the salt.
	list = append(list, bottle.Species{Name: "Na+", Charge: 1, Parts: bottle.Parts{"Na+": 1}})
	list = append(list, bottle.Species{Name: "Cl-", Charge: -1, Parts: bottle.Parts{"Cl-": 1}})
	fmt.Println("name  measured  no salt  with salt  strength")
	for n, line := range strings.Split(strings.TrimSpace(string(text)), "\n") {
		if n == 0 {
			continue // the names of the columns
		}
		name, x, err := row(line)
		if err != nil {
			return fmt.Errorf("%s, line %d: %w", path, n+1, err)
		}
		m1, m2, measured := x[0], x[1], x[2]
		totals, err := bottle.Totals(list, map[string]float64{
			"H2PO4-": m1, "Cl-": m1, "HPO4-2": m2, "Na+": 2*m1 + 2*m2,
		})
		if err != nil {
			return err
		}
		plain, err := bottle.Solve(list, totals)
		if err != nil {
			return fmt.Errorf("%s: %w", name, err)
		}
		salt, err := bottle.SolveWithSalt(list, totals)
		if err != nil {
			return fmt.Errorf("%s: %w", name, err)
		}
		fmt.Printf("%-4s  %8.3f  %7.3f  %9.3f  %8.4f\n",
			name, measured, plain.PH(), salt.PH(), bottle.Strength(list, salt.Amounts))
	}
	return nil
}

// row reads the name and the first three numbers of a line: m1, m2 and the pH at 25 °C.
func row(line string) (string, []float64, error) {
	fields := strings.Split(strings.TrimSpace(line), ",")
	if len(fields) < 4 {
		return "", nil, fmt.Errorf("found %d fields; expected at least 4", len(fields))
	}
	x := []float64{}
	for _, field := range fields[1:4] {
		number, err := strconv.ParseFloat(field, 64)
		if err != nil {
			return "", nil, fmt.Errorf("found %q; expected a number", field)
		}
		x = append(x, number)
	}
	return fields[0], x, nil
}
