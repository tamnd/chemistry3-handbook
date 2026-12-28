// Command 11-water-from-three finds the charges that three points need for the dipole
// moment of water. With the folder of the data it also compares five rules for charges,
// for all runs that the folder holds.
//
//	go run ./Q2/cmd/11-water-from-three
//	go run ./Q2/cmd/11-water-from-three ../data/Q2
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"path/filepath"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/poles"
)

var (
	sets      = []string{"sto-3g", "6-31g*", "def2-tzvp", "aug-cc-pvtz"}
	rules     = []string{"Mulliken", "Loewdin", "intrinsic", "Hirshfeld", "field"}
	molecules = []string{"water", "formaldehyde", "methanol", "ammonia", "dimethyl-ether", "acetone"}
)

func main() {
	if len(os.Args) > 2 {
		stop("wanted no word, or the folder of the data, as in: ../data/Q2")
	}
	fmt.Println("water, three points: dipole/D  oxygen  each hydrogen")
	for _, d := range []float64{1.855, 2.35} {
		q := poles.Water(d, 95.78, 104.48)
		fmt.Printf("%30.3f %7.3f %14.3f\n", d, q, -q/2)
	}
	if len(os.Args) == 2 {
		compare(os.Args[1])
	}
}

// region compare

func compare(folder string) {
	places := read(folder, "places.csv")
	charges := read(folder, "charges.csv")
	dipoles := read(folder, "dipoles.csv")
	fmt.Printf("\n%-15s %-12s %5s", "dipole/D", "set", "cloud")
	for _, rule := range rules {
		fmt.Printf(" %9s", rule)
	}
	fmt.Println()
	for _, name := range molecules {
		at := [][3]float64{}
		for _, r := range pick(places, name, "") {
			at = append(at, [3]float64{number(r["x_pm"]), number(r["y_pm"]), number(r["z_pm"])})
		}
		for _, set := range sets {
			cloud := pick(dipoles, name, set)
			if len(cloud) == 0 {
				continue // this run is still to come
			}
			fmt.Printf("%-15s %-12s %5.2f", name, set, poles.Long([3]float64{
				number(cloud[0]["x_D"]), number(cloud[0]["y_D"]), number(cloud[0]["z_D"])}))
			for _, rule := range rules {
				q := []float64{}
				for _, r := range pick(charges, name, set) {
					q = append(q, number(r[rule]))
				}
				fmt.Printf(" %9.2f", poles.Long(poles.Dipole(q, at)))
			}
			fmt.Println()
		}
	}
}

// endregion

// pick gives the rows of one molecule, and of one set if the table has several.
func pick(rows []map[string]string, name, set string) (out []map[string]string) {
	for _, r := range rows {
		if r["structure"] == name && r["set"] == set {
			out = append(out, r)
		}
	}
	return out
}

func number(s string) float64 {
	v, err := strconv.ParseFloat(s, 64)
	if err != nil {
		stop(fmt.Sprintf("found %q where a number should be", s))
	}
	return v
}

func read(folder, file string) (out []map[string]string) {
	path := filepath.Join(folder, "charges-3", "extract", file)
	f, err := os.Open(path)
	if err != nil {
		stop("cannot open " + path)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil || len(rows) < 2 {
		stop("cannot read " + path)
	}
	for _, row := range rows[1:] {
		m := map[string]string{}
		for i, name := range rows[0] {
			m[name] = row[i]
		}
		out = append(out, m)
	}
	return out
}

func stop(why string) {
	fmt.Fprintln(os.Stderr, "11-water-from-three:", why)
	os.Exit(2)
}
