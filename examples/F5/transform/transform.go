// Package transform turns a record that an instrument wrote into a spectrum, and back. Every step is the plain way: it
// follows the sum of the chapter "Spectra" letter by letter, and it is slow on purpose.
package transform

import "math"

// region hand
// hand gives the arrow of length 1 after n steps against the clock.
// One full turn has as many steps as all says.
func hand(n, all int) complex128 {
	angle := 2 * math.Pi * float64(n%all) / float64(all)
	return complex(math.Cos(angle), math.Sin(angle))
}

// endregion

// region forward
// Forward gives one number for each frequency: 0 turns, 1 turn, 2 turns
// and so on, in the time of the whole record.
func Forward(y []complex128) []complex128 {
	result := []complex128{}
	for j := range y { // j turns in the whole record
		sum := 0 + 0i
		for n, reading := range y {
			sum += reading * hand(-j*n, len(y))
		}
		result = append(result, sum)
	}
	return result
}

// endregion

// region back
// Back gives the readings again from the numbers of Forward.
func Back(numbers []complex128) []complex128 {
	readings := []complex128{}
	for n := range numbers {
		sum := 0 + 0i
		for j, number := range numbers {
			sum += number * hand(j*n, len(numbers))
		}
		readings = append(readings, sum/complex(float64(len(numbers)), 0))
	}
	return readings
}

// endregion

// Numbers makes complex numbers from plain readings. The second part of each is 0.
func Numbers(readings []float64) []complex128 {
	y := []complex128{}
	for _, reading := range readings {
		y = append(y, complex(reading, 0))
	}
	return y
}
