// This program fits 18 runs of an enzyme at once, and then again with runs from a bag.
package main

import (
	"fmt"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

const folder = "../data/P4/frere-enzyme/extract/"

// columns reads a file and gives the columns with these names.
func columns(name string, names ...string) ([][]float64, error) {
	file, err := os.Open(folder + name)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	read, err := table.Read(file)
	if err != nil {
		return nil, fmt.Errorf("%s: %v", name, err)
	}
	result := [][]float64{}
	for _, column := range names {
		numbers, err := read.Column(column)
		if err != nil {
			return nil, err
		}
		result = append(result, numbers)
	}
	return result, nil
}

// region left
// left gives what is left of a start s0 (µmol/L) after t seconds, when k is K_M and v is V.
// It solves s0 - s + k ln(s0/s) = v t with Newton's method.
func left(s0, k, v, t float64) float64 {
	s := s0 * math.Exp(-v*t/k)
	for range 30 {
		step := (s0 - s + k*math.Log(s0/s) - v*t) / (1 + k/s)
		s = s + step
		if step < 1e-10*s {
			break
		}
	}
	return s
}

// endregion

func main() {
	runs, err := columns("runs.csv", "run", "absorbance_end")
	if err != nil {
		fmt.Println(err)
		return
	}
	readings, err := columns("readings.csv", "run", "time_s", "absorbance")
	if err != nil {
		fmt.Println(err)
		return
	}
	end := map[float64]float64{} // the absorbance at the end of each run
	for i, run := range runs[0] {
		end[run] = runs[1][i]
	}
	names, times := readings[0], readings[1]
	start := map[float64]float64{}     // the dye at the start of each run
	members := map[float64][]float64{} // the places of the readings of each run
	y := []float64{}                   // the dye that is left at each reading
	for i, run := range names {
		s := (end[run] - readings[2][i]) / 0.015
		if times[i] == 0 {
			start[run] = s
		}
		y = append(y, s)
		members[run] = append(members[run], float64(i))
	}

	// region law
	// law takes the number of a reading, and looks up its run and its time.
	law := func(p []float64, reading float64) float64 {
		i := int(reading)
		return left(start[names[i]], p[0], p[1], times[i])
	}
	// endregion

	// region again
	// fitRuns fits all readings of these runs. A run that is there twice counts twice.
	fitRuns := func(chosen []float64) (fit.Result, error) {
		x, dye := []float64{}, []float64{}
		for _, run := range chosen {
			for _, reading := range members[run] {
				x = append(x, reading)
				dye = append(dye, y[int(reading)])
			}
		}
		return fit.Fit(law, x, dye, []float64{30, 0.5})
	}
	// endregion

	all := runs[0]
	best, err := fitRuns(all)
	if err != nil {
		fmt.Println(err)
		return
	}
	x := []float64{}
	for i := range y {
		x = append(x, float64(i))
	}
	fmt.Println(len(all), "runs,", len(y), "readings")
	fmt.Printf("one fit:    K %.1f ± %.2f   V %.3f ± %.3f   tied %.3f\n",
		best.P[0], best.U[0], best.P[1], best.U[1], fit.Tied(law, best.P, x))

	// region bag
	die := fit.Dice(1921)
	manyK, manyV := []float64{}, []float64{}
	for range 300 {
		chosen := []float64{}
		for _, i := range fit.Draw(len(all), die) {
			chosen = append(chosen, all[i])
		}
		again, err := fitRuns(chosen)
		if err != nil {
			fmt.Println(err)
			return
		}
		manyK = append(manyK, again.P[0])
		manyV = append(manyV, again.P[1])
	}
	_, uK := fit.Scatter(manyK)
	_, uV := fit.Scatter(manyV)
	// endregion
	fmt.Printf("300 bags:   K ± %.1f   V ± %.3f\n", uK, uV)
	fmt.Print("first bag: ")
	for _, i := range fit.Draw(len(all), fit.Dice(1921)) {
		fmt.Printf(" %.0f", all[i])
	}
	fmt.Println()
	for i := range 5 {
		fmt.Printf("bag %d: K %.1f  V %.3f\n", i+1, manyK[i], manyV[i])
	}
}
