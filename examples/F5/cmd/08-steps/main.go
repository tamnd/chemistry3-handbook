// Command 08-steps follows the three invented steps of A, B and C with steps of one length. It is the program of the lab.
//
//	go run ./F5/cmd/08-steps beginning 0.001 40
//
// The first word is the method: beginning, middle or end. Then come the length of a step and the end of the run, in seconds.
package main

import (
	"fmt"
	"math"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/F5/network"
)

func main() {
	if len(os.Args) != 4 {
		stop(fmt.Errorf("wanted a method, a step and a time, as in: beginning 0.001 40"))
	}
	method := os.Args[1]
	h, err1 := strconv.ParseFloat(os.Args[2], 64)
	until, err2 := strconv.ParseFloat(os.Args[3], 64)
	if err1 != nil || err2 != nil || !(h > 0 && until >= h && until/h < 1e8) {
		stop(fmt.Errorf("found the step %q and the time %q; wanted two numbers, and at most 1e8 steps", os.Args[2], os.Args[3]))
	}
	n, err := network.Open("F5/data/08-robertson.txt")
	if err != nil {
		stop(err)
	}
	// region run
	c := []float64{1, 0, 0}
	steps := int(math.Round(until / h))
	below := 0.0 // the first time at which an amount is below zero
	for k := 1; k <= steps; k++ {
		c, err = n.Step(method, c, h)
		if err != nil {
			stop(err)
		}
		if below == 0 && min(c[0], c[1], c[2]) < 0 {
			below = float64(k) * h
		}
		if !(math.Abs(c[1]) < 1e6) { // also true for NaN
			fmt.Printf("%d steps: the run broke at %.4g s\n", k, float64(k)*h)
			break
		}
	}
	// endregion
	if math.Abs(c[1]) < 1e6 {
		fmt.Printf("%d steps, at %.6g s: A %.7g  B %.7g  C %.7g\n", steps, float64(steps)*h, c[0], c[1], c[2])
	}
	if below > 0 {
		fmt.Printf("an amount was below zero for the first time at %.4g s\n", below)
	}
}

func stop(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}
