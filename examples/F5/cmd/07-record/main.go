// The lab of Chapter 7: one record, and three spectra of it.
package main

import (
	"fmt"
	"math/cmplx"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/transform"
)

func main() {
	if len(os.Args) != 2 {
		fmt.Println("write the name of one file behind the command, for example F5/data/07-three-lines.csv")
		os.Exit(1)
	}
	file, err := os.Open(os.Args[1])
	if err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
	defer file.Close()
	step, whole, err := transform.Read(file)
	if err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
	// region three
	quarter := len(whole) / 4
	spectrum("whole record, hard end", whole, step)
	spectrum("half of it, hard end", whole[quarter:3*quarter], step)
	spectrum("whole record, soft end", transform.Hann(whole), step)
	// endregion
}

// region spectrum
// spectrum prints the sizes between 970 and 1070 per centimetre.
// The highest of all is 100. The step is in centimetres.
func spectrum(name string, readings []float64, step float64) {
	fmt.Println(name)
	numbers := transform.Forward(transform.Numbers(readings))
	half := numbers[:len(numbers)/2] // the second half is a mirror
	highest := 0.0
	for _, number := range half {
		highest = max(highest, cmplx.Abs(number))
	}
	length := float64(len(readings)) * step
	for j, number := range half {
		wavenumber := float64(j) / length
		if wavenumber > 970 && wavenumber < 1070 {
			fmt.Printf("%7.1f %6.1f\n", wavenumber, 100*cmplx.Abs(number)/highest)
		}
	}
}

// endregion
