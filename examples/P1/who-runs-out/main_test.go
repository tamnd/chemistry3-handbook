package main

import (
	"math"
	"strings"
	"testing"
)

// The worked examples of Chapter 3 and the box of ammonia that the reader can count.
func TestExamples(t *testing.T) {
	for _, x := range []struct {
		name        string
		start, coef []float64
		end         []float64
		tol         float64
	}{
		{"the box of ammonia, molecules", []float64{4, 6, 0}, []float64{-1, -3, 2}, []float64{2, 0, 4}, 1e-12},
		{"glass 2, soda, acid and gas, mmol", []float64{23.81, 5.205, 0}, []float64{-3, -1, 3}, []float64{8.195, 0, 15.615}, 1e-9},
		{"glass 5, mmol", []float64{23.808, 15.615, 0, 0, 0}, []float64{-3, -1, 3, 3, 1}, []float64{0, 7.679, 23.808, 23.808, 7.936}, 1e-9},
		{"the blast furnace, mol", []float64{10 / 159.687, 10 / 28.010, 0, 0}, []float64{-1, -3, 2, 3}, []float64{0, 0.1691, 0.1252, 0.1879}, 1e-4},
		{"methane, mol", []float64{16.0 / 16.043, 48.0 / 31.998, 0, 0}, []float64{-1, -2, 1, 2}, []float64{0.247, 0, 0.750, 1.500}, 5e-4},
	} {
		change, end := table(x.start, x.coef)
		for i := range end {
			if math.Abs(end[i]-x.end[i]) > x.tol {
				t.Errorf("%s: the end is %v, want %v", x.name, end, x.end)
				break
			}
			// The recipe is in the middle row, and only there.
			if r := change[i] / x.coef[i]; math.Abs(r-change[0]/x.coef[0]) > 1e-12 {
				t.Errorf("%s: the change %v does not follow the coefficients %v", x.name, change, x.coef)
			}
		}
	}
}

func TestRun(t *testing.T) {
	var b strings.Builder
	if err := run(strings.Fields("N2 -1 4 H2 -3 6 NH3 2 0"), &b); err != nil {
		t.Fatal(err)
	}
	want := `                N2        H2       NH3
start        4.000     6.000     0.000
change      -2.000    -6.000     4.000
end          2.000     0.000     4.000
`
	if b.String() != want {
		t.Errorf("got\n%s\nwant\n%s", b.String(), want)
	}
	for _, bad := range []string{"", "N2", "N2 -1", "N2 1 4", "N2 0 4", "N2 -1 -4", "N2 -1 x", "N2 -1 4 H2"} {
		if run(strings.Fields(bad), &b) == nil {
			t.Errorf("%q gives no error", bad)
		}
	}
}
