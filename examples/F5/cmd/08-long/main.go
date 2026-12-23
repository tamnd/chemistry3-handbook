// Command 08-long follows A, B and C to 400,000 seconds with steps that the program chooses.
//
//	go run ./F5/cmd/08-long 1e-4
//
// The number is the tolerance: the share of an amount that one step may get wrong.
package main

import (
	"fmt"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/F5/network"
)

func main() {
	share := 1e-4
	if len(os.Args) > 1 {
		v, err := strconv.ParseFloat(os.Args[1], 64)
		if err != nil {
			stop(fmt.Errorf("found %q; wanted a tolerance such as 1e-4", os.Args[1]))
		}
		share = v
	}
	n, err := network.Open("F5/data/08-robertson.txt")
	if err != nil {
		stop(err)
	}
	// region run
	times := []float64{0.4, 4, 40, 400, 4e3, 4e4, 4e5}
	tol := network.Tolerance{Share: share, Floor: share * 1e-6}
	rows, work, err := network.Follow(n, []float64{1, 0, 0}, times, tol)
	if err != nil {
		stop(err)
	}
	for r, c := range rows {
		fmt.Printf("%7g s  A %.6f  B %.4e  C %.6f\n", times[r], c[0], c[1], c[2])
	}
	fmt.Println(work.Steps, "steps,", work.Refused, "refused; the next step would have", int(work.Next), "s")
	// endregion
}

func stop(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}
