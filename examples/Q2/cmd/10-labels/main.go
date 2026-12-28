// Command 10-labels compares the measured curves of two bottles without labels with the
// computed lines of two candidates.
//
//	go run ./Q2/cmd/10-labels ../data/Q2 0.96 40
//
// The words are the folder of the data, the factor for the waves and the width of a line
// in 1/cm. The curves are compared from 700 to 1600 1/cm.
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"path/filepath"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/spectrum"
)

func main() {
	if len(os.Args) != 4 {
		stop("wanted a folder, a factor and a width, as in: ../data/Q2 0.96 40")
	}
	factor, err1 := strconv.ParseFloat(os.Args[2], 64)
	width, err2 := strconv.ParseFloat(os.Args[3], 64)
	if err1 != nil || err2 != nil || !(factor >= 0.5 && factor <= 1.5) || !(width >= 1 && width <= 500) {
		stop(fmt.Sprintf("found the factor %q and the width %q; wanted 0.5 to 1.5 and 1 to 500", os.Args[2], os.Args[3]))
	}
	films := read(os.Args[1], "frozen-films", "films.csv")
	waves := read(os.Args[1], "spectra-5", "waves.csv")
	labels(films, waves, factor, width)
}

// region labels

func labels(films, waves []map[string]string, factor, width float64) {
	at, bottle := []float64{}, map[string][]float64{}
	for _, row := range films {
		if v := number(row["wavenumber_per_cm"]); v >= 700 && v <= 1600 {
			at = append(at, v)
			bottle["A"] = append(bottle["A"], number(row["dimethyl-ether"]))
			bottle["B"] = append(bottle["B"], number(row["ethanol"]))
		}
	}
	lines := map[string][]spectrum.Line{}
	for _, row := range waves {
		if row["method"] == "B3LYP" && row["set"] == "6-31g*" {
			lines[row["structure"]] = append(lines[row["structure"]],
				spectrum.Line{Wave: number(row["wave_per_cm"]), Strength: number(row["strength_km_per_mol"])})
		}
	}
	fmt.Println("bottle  ethanol-anti  ethanol-gauche  dimethyl-ether")
	for _, b := range []string{"A", "B"} {
		fmt.Printf("%-6s", b)
		for i, name := range []string{"ethanol-anti", "ethanol-gauche", "dimethyl-ether"} {
			y := spectrum.Curve(lines[name], factor, width, at)
			fmt.Printf("%*.2f", []int{14, 16, 16}[i], spectrum.Likeness(bottle[b], y))
		}
		fmt.Println()
	}
}

// endregion

func read(folder, set, file string) []map[string]string {
	path := filepath.Join(folder, set, "extract", file)
	f, err := os.Open(path)
	if err != nil {
		stop("found no table at " + path)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil || len(rows) < 2 {
		stop("wanted a table with commas in " + path)
	}
	out := make([]map[string]string, 0, len(rows)-1)
	for _, r := range rows[1:] {
		m := map[string]string{}
		for i, name := range rows[0] {
			m[name] = r[i]
		}
		out = append(out, m)
	}
	return out
}

func number(s string) float64 {
	x, err := strconv.ParseFloat(s, 64)
	if err != nil {
		stop(fmt.Sprintf("found %q where a number belongs", s))
	}
	return x
}

func stop(message string) {
	fmt.Fprintln(os.Stderr, "10-labels: "+message)
	os.Exit(2)
}
