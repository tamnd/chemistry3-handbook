package price

import (
	"math"
	"testing"
)

func TestIntegrals(t *testing.T) {
	// Counted by hand for 2; the others from a list of all pairs of pairs
	for functions, want := range map[int]int{1: 1, 2: 6, 7: 406, 13: 4186, 24: 45150, 30: 108345, 58: 1464616, 115: 22247785} {
		if got := Integrals(functions); got != want {
			t.Errorf("%d functions: %d integrals, want %d", functions, got, want)
		}
	}
	n := 0
	for a := 0; a < 7; a++ {
		for b := 0; b <= a; b++ {
			for c := 0; c <= a; c++ {
				for d := 0; d <= c; d++ {
					if a*(a+1)/2+b >= c*(c+1)/2+d {
						n++
					}
				}
			}
		}
	}
	if n != 406 {
		t.Errorf("the list has %d, want 406", n)
	}
}

func TestTime(t *testing.T) {
	for power, want := range map[float64]float64{3: 8, 4: 16, 5: 32, 7: 128} {
		if got := Time(1, 2, power); math.Abs(got-want) > 1e-9 {
			t.Errorf("power %g: %g, want %g", power, got, want)
		}
	}
}

func TestGigabytes(t *testing.T) {
	if got := Gigabytes(22247785); math.Abs(got-0.17798228) > 1e-9 {
		t.Errorf("%g GB, want 0.178", got)
	}
}
