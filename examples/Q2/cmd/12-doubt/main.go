// Command 12-doubt reads a table of measured and computed energies and says how wrong the computed ones are.
//
//	go run ./Q2/cmd/12-doubt ../data/Q2/hydration-kinds/extract/hydration.csv
//	go run ./Q2/cmd/12-doubt ../data/Q2/hydration-kinds/extract/hydration.csv ethane hexane
//
// With names behind the file it takes these molecules only. The table is in kcal/mol, the output in kJ/mol.
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"slices"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/doubt"
)

// Student's factors for 95 of 100, by the number of free distances.
var student = map[int]float64{5: 2.571, 6: 2.447, 8: 2.306, 9: 2.262, 10: 2.228, 13: 2.160, 14: 2.145, 19: 2.093, 20: 2.086, 72: 1.993, 73: 1.993}

func main() {
	if len(os.Args) < 2 {
		stop("wanted a table, and perhaps names of molecules")
	}
	kinds, errs, err := read(os.Args[1], os.Args[2:])
	if err != nil {
		stop(err.Error())
	}
	fmt.Println("kind                    n   ME  MAE RMSE worst  95 % of the MAE    next one   held")
	for _, kind := range kinds {
		show(kind, errs[kind])
	}
}

func show(kind string, d []float64) {
	n := len(d)
	t, u := student[n-1], student[n-2]
	if t == 0 || u == 0 {
		stop(fmt.Sprintf("no factor for %d molecules; add one to the list student", n))
	}
	me, mae, rms, worst := doubt.Four(d)
	low, high := doubt.Again(d, 2014, 1000)
	middle, half := doubt.Next(d, t)
	fmt.Printf("%-20s %4d %4.1f %4.1f %4.1f %5.1f %9.1f to %.1f %8.1f ± %.1f %3d of %d\n",
		kind, n, me, mae, rms, worst, low, high, middle, half, doubt.Leave(d, u), n)
}

// read gives the kinds in the order of the file and the errors of each kind. All of them come under "all" too.
func read(name string, wanted []string) ([]string, map[string][]float64, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, nil, err
	}
	defer file.Close()
	lines, err := csv.NewReader(file).ReadAll()
	if err != nil {
		return nil, nil, err
	}
	kinds, errs, found := []string{"all"}, map[string][]float64{}, 0
	for _, line := range lines[1:] {
		if len(wanted) > 0 && !slices.Contains(wanted, line[1]) {
			continue
		}
		measured, err1 := strconv.ParseFloat(line[3], 64)
		computed, err2 := strconv.ParseFloat(line[4], 64)
		if err1 != nil || err2 != nil {
			return nil, nil, fmt.Errorf("%s: no two numbers in the line of %s", name, line[1])
		}
		d := (computed - measured) * 4.184
		found++
		errs["all"] = append(errs["all"], d)
		if len(wanted) == 0 {
			if !slices.Contains(kinds, line[0]) {
				kinds = append(kinds, line[0])
			}
			errs[line[0]] = append(errs[line[0]], d)
		}
	}
	if len(wanted) > 0 && found != len(wanted) {
		return nil, nil, fmt.Errorf("%s: found %d of %d names", name, found, len(wanted))
	}
	return kinds, errs, nil
}

func stop(why string) {
	fmt.Fprintln(os.Stderr, "12-doubt:", why)
	os.Exit(1)
}
