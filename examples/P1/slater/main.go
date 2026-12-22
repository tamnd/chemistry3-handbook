// What is left of the pull of the nucleus for an outer electron, by the rules of Slater in Section 8.1 of P1.
//
//	go run ./P1/slater 17 2 8 7
//
// The first number counts the protons. The others count the electrons in each shell, from the inside. The outer electron is
// in an s or a p room. As in the text, there is no 3.7 for the shell 4.
package main

import (
	"fmt"
	"io"
	"os"
	"strconv"
)

// region charge
// charge gives the protons that an outer electron still feels.
func charge(protons int, shells []int) float64 {
	hidden := 0.0
	outer := len(shells) - 1
	for n, e := range shells {
		switch {
		case n == outer && n == 0:
			hidden += 0.30 * float64(e-1) // the two in 1s
		case n == outer:
			hidden += 0.35 * float64(e-1) // no electron hides itself
		case n == outer-1:
			hidden += 0.85 * float64(e)
		default:
			hidden += 1.00 * float64(e)
		}
	}
	return float64(protons) - hidden
}

// endregion

func run(args []string, w io.Writer) error {
	if len(args) < 2 || len(args) > 8 {
		return fmt.Errorf("give the protons and then the electrons of each shell, as 17 2 8 7")
	}
	var numbers []int
	for i, a := range args {
		n, err := strconv.Atoi(a)
		if err != nil || n < 1 || n > 118 {
			return fmt.Errorf("%q is no whole number from 1 to 118", a)
		}
		if i > 0 && n > 2*i*i {
			return fmt.Errorf("the shell %d has room for %d electrons, and not for %d", i, 2*i*i, n)
		}
		numbers = append(numbers, n)
	}
	z := charge(numbers[0], numbers[1:])
	fmt.Fprintf(w, "hidden %.2f, left %.2f\n", float64(numbers[0])-z, z)
	return nil
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "slater:", err)
		os.Exit(2)
	}
}
