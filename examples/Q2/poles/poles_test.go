package poles

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, by float64) {
	t.Helper()
	if !(math.Abs(got-want) <= by) {
		t.Errorf("%s: got %v, wanted %v", name, got, want)
	}
}

func TestWaterGoesThereAndBack(t *testing.T) {
	q := Water(1.855, 95.78, 104.48)
	near(t, "oxygen", q, -0.6585, 0.0005)
	near(t, "oxygen of the model", Water(2.35, 95.78, 104.48), -0.834, 0.001)
	h := 95.78 * math.Cos(52.24*math.Pi/180)
	w := 95.78 * math.Sin(52.24*math.Pi/180)
	d := Dipole([]float64{q, -q / 2, -q / 2}, [][3]float64{{}, {0, w, h}, {0, -w, h}})
	near(t, "dipole moment", Long(d), 1.855, 1e-9)
	near(t, "side", d[1], 0, 1e-12)
}

func TestZeroPointOfAMoleculeAndOfAnIon(t *testing.T) {
	at := [][3]float64{{0, 0, 0}, {120.6, 0, 0}, {-59, 94, 0}, {-59, -94, 0}}
	moved := make([][3]float64, len(at))
	for i, p := range at {
		moved[i] = [3]float64{p[0] - 100, p[1], p[2]}
	}
	q := []float64{0.1, -0.3, 0.1, 0.1}
	near(t, "a molecule", Dipole(q, at)[0]-Dipole(q, moved)[0], 0, 1e-12)
	near(t, "its dipole moment", Dipole(q, at)[0], -2.3046, 1e-3)
	q[0] = 1.1
	near(t, "an ion", Dipole(q, at)[0]-Dipole(q, moved)[0], 4.8032, 1e-9)
}

func TestHalvesOfTwoFunctions(t *testing.T) {
	c, over := []float64{0.40, 0.75}, 0.50
	norm := c[0]*c[0] + c[1]*c[1] + 2*c[0]*c[1]*over
	p := [][]float64{{0, 0}, {0, 0}}
	for i := range p {
		for j := range p {
			p[i][j] = 2 * c[i] * c[j] / norm
		}
	}
	n := Halves(p, [][]float64{{1, over}, {over, 1}}, []int{0, 1}, 2)
	near(t, "atom 1", n[0], 0.606, 0.001)
	near(t, "atom 2", n[1], 1.394, 0.001)
	near(t, "sum", n[0]+n[1], 2, 1e-12)
	all := Halves(p, [][]float64{{1, over}, {over, 1}}, []int{1, 1}, 2)
	near(t, "an atom without functions", all[0], 0, 0)
}
