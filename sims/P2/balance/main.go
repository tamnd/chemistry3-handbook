// Command balance balances a chemical equation with whole numbers and says how many free numbers it has
// (docs/plan/volumes/P2.md, Chapter 1). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P2/balance/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

// shown are the equations of the chapter.
var shown = []string{
	"C2H5OH O2 CO2 H2O",
	"NaHCO3 C6H8O7 Na3C6H5O7 CO2 H2O",
	"C2H5OH O2 CO2",
	"C O2 CO CO2",
	"MnO4- H2O2 H+ Mn^2+ O2 H2O",
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "balance:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("balance", flag.ContinueOnError)
	fs.SetOutput(w)
	dir := fs.String("out", "", "write the equations of the chapter as JSON into this folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	lists := [][]string{fs.Args()}
	if fs.NArg() == 0 {
		lists = nil
		for _, s := range shown {
			lists = append(lists, strings.Fields(s))
		}
	}
	var all []map[string]any
	for _, names := range lists {
		rows, a, basis, err := model.Balance(names)
		if err != nil {
			return err
		}
		var lines []string
		for _, v := range basis {
			lines = append(lines, model.Equation(names, v))
		}
		fmt.Fprintf(w, "%s: %d free\n", strings.Join(names, ", "), len(basis))
		for _, l := range lines {
			fmt.Fprintln(w, "  "+l)
		}
		_, _, steps := model.Reduce(a)
		all = append(all, map[string]any{"substances": names, "rows": rows, "free": len(basis), "solutions": lines, "steps": steps})
	}
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.TrimSpace("go run ./P2/balance -out DIR "+strings.Join(fs.Args(), " ")))
	if err != nil {
		return err
	}
	return d.JSON("equations.json", map[string]any{"equations": all})
}
