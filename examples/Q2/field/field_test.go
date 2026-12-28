package field

import (
	"math"
	"testing"
)

func near(a, b, limit float64) bool { return math.Abs(a-b) <= limit }

// The wanted numbers were found with a pencil, from the formulas of the chapter.
func TestTerms(t *testing.T) {
	butane := [3]float64{8.21, -4.72, 12.17} // seven points of GFN2-xTB
	cases := []struct {
		name            string
		got, want, near float64
	}{
		{"a bond 10 pm too long", Stretch(162.3, 152.3, 0.1313), 13.13, 1e-9},
		{"a bond 10 pm too short", Stretch(142.3, 152.3, 0.1313), 13.13, 1e-9},
		{"an angle 10 degrees too wide", Bend(121.8, 111.8, 0.0935), 9.35, 1e-9},
		{"butane, the ends together", Twist(0, butane), 8.21 + 12.17, 1e-9},
		{"butane at 60 degrees", Twist(60, butane), 0.75 * (8.21 - 4.72), 1e-9},
		{"butane at 90 degrees", Twist(90, butane), 8.21/2 - 4.72 + 12.17/2, 1e-9},
		{"butane at 120 degrees", Twist(120, butane), 0.25*8.21 - 0.75*4.72 + 12.17, 1e-9},
		{"butane, the ends apart", Twist(180, butane), 0, 1e-9},
		{"a pair at its size", Pair(348.6, 348.6, 0.9811), 0, 1e-9},
		{"a pair at the lowest point", Pair(348.6*math.Pow(2, 1.0/6), 348.6, 0.9811), -0.9811, 1e-9},
		{"two charges at 1000 pm", Charges(1000, 1, -1), -138.935458, 1e-9},
		{"the constant from e, N and the electric constant", Coulomb,
			math.Pow(1.602176634e-19, 2) * 6.02214076e23 / (4 * math.Pi * 8.8541878188e-12) * 1e12 / 1000, 0.001},
	}
	for _, c := range cases {
		if !near(c.got, c.want, c.near) {
			t.Errorf("%s: %.6f, want %.6f", c.name, c.got, c.want)
		}
	}
}
