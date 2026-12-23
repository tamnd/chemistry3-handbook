// This program reads run 26 of Daniels and Johnston (1921) and finds the constant in two ways.
package main

import (
	"fmt"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

// atStart is the pressure of the gas at the start, in mmHg, from the last line of the table.
const atStart = 331.3

// read gives the times and the pressures of the gas that has reacted.
func read(name string) ([]float64, []float64, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, nil, err
	}
	defer file.Close()
	run, err := table.Read(file)
	if err != nil {
		return nil, nil, fmt.Errorf("%s: %v", name, err)
	}
	t, err := run.Column("t_min")
	if err != nil {
		return nil, nil, err
	}
	gone, err := run.Column("p_mmHg")
	return t, gone, err
}

func main() {
	if _, _, err := read("../data/P2/daniels-johnston-1921/extract/run-26.csv"); err != nil {
		fmt.Println(err)
	}
	t, gone, err := read("F5/data/05-run-26.csv")
	if err != nil {
		fmt.Println(err)
		return
	}
	// region two
	left, logs := []float64{}, []float64{}
	for _, p := range gone {
		left = append(left, atStart-p)
		logs = append(logs, math.Log(atStart-p))
	}
	straight := func(p []float64, t float64) float64 { return p[0] - p[1]*t }
	fading := func(p []float64, t float64) float64 { return p[0] * math.Exp(-p[1]*t) }
	line, err := fit.Fit(straight, t, logs, []float64{5.8, 0.09})
	if err != nil {
		fmt.Println(err)
		return
	}
	curve, err := fit.Fit(fading, t, left, []float64{331, 0.09})
	if err != nil {
		fmt.Println(err)
		return
	}
	// endregion
	fmt.Println(len(t), "readings")
	fmt.Printf("line of logarithms: k %.4f, uncertainty %.4f per minute\n", line.P[1], line.U[1])
	fmt.Printf("curve:              k %.4f, uncertainty %.4f per minute\n", curve.P[1], curve.U[1])
	fmt.Printf("largest miss of the curve: %.1f mmHg\n", largest(fit.Misses(fading, curve.P, t, left)))
}

// largest gives the miss that is farthest from zero.
func largest(misses []float64) float64 {
	far := 0.0
	for _, r := range misses {
		if math.Abs(r) > math.Abs(far) {
			far = r
		}
	}
	return far
}
