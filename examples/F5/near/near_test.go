package near

import (
	"math"
	"testing"
)

// Each answer of this table was found with a pencil: the distance on one side, the share of want on the other side.
func TestNear(t *testing.T) {
	a, b, c := 0.1, 0.2, 0.3
	for _, x := range []struct {
		got, want, share float64
		answer           bool
	}{
		{a + b, c, 1e-12, true},
		{a + b, c, 0, false},
		{18.015, 18.015, 0, true},
		{18.015, 18.02, 1e-3, true},
		{18.015, 18.02, 1e-4, false},
		{18.02, 18.015, 1e-3, true},
		{-7.5, 7.5, 0.1, false},
		{-7.5, -7.6, 0.1, true},
		{1.8e-10, 1.7e-10, 0.1, true},
		{1.8e-10, 0, 0.1, false},
		{0, 0, 0.1, true},
		{math.NaN(), 1, 0.1, false},
		{1, math.NaN(), 0.1, false},
	} {
		if Near(x.got, x.want, x.share) != x.answer {
			t.Errorf("Near(%v, %v, %v) is %v, want %v", x.got, x.want, x.share, !x.answer, x.answer)
		}
	}
}
