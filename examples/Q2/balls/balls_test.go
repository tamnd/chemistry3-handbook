package balls

import (
	"math"
	"testing"
)

func near(a, b, limit float64) bool { return math.Abs(a-b) <= limit }

// two puts two balls into a wide box, so that the pencil of the chapter can follow.
func two(r float64) *Box {
	b := Argon()
	b.Side, b.Cut = 100, 40
	b.X = [][3]float64{{0, 0, 0}, {r, 0, 0}}
	b.V, b.F = make([][3]float64, 2), make([][3]float64, 2)
	return b
}

// The force on a ball is minus the slope of the energy. The slope comes from two
// energies, with one ball moved a little.
func TestForceIsTheSlope(t *testing.T) {
	b := Argon()
	b.Push(400, 3)
	b.Forces()
	for k := 0; k < 100; k++ {
		b.Step(0.01)
	}
	force := append([][3]float64{}, b.F...)
	const h = 1e-6
	for _, i := range []int{0, 17, 50, 107} {
		for c := 0; c < 3; c++ {
			b.X[i][c] += h
			up := b.Forces()
			b.X[i][c] -= 2 * h
			down := b.Forces()
			b.X[i][c] += h
			if want := -(up - down) / (2 * h); !near(force[i][c], want, 1e-3+1e-5*math.Abs(want)) {
				t.Errorf("ball %d, direction %d: force %.5f, slope %.5f", i, c, force[i][c], want)
			}
		}
	}
}

// Each push has its counterpart, so all forces together are zero.
func TestForcesCancel(t *testing.T) {
	b := Argon()
	b.Push(400, 5)
	b.Forces()
	for k := 0; k < 50; k++ {
		b.Step(0.01)
	}
	sum := [3]float64{}
	for _, f := range b.F {
		for c := range f {
			sum[c] += f[c]
		}
	}
	for c := range sum {
		if !near(sum[c], 0, 1e-8) {
			t.Errorf("direction %d: the forces add up to %g", c, sum[c])
		}
	}
}

// Half the step gives a quarter of the error of the energy, or nearly so.
func TestHalfTheStep(t *testing.T) {
	spread := func(dt float64) float64 {
		b := two(0.42)
		u := b.Forces()
		most := 0.0
		for s := 0.0; s < 5; s += dt {
			energy := b.Step(dt)
			motion, _ := b.Motion()
			most = math.Max(most, math.Abs(energy+motion-u))
		}
		return most
	}
	for _, dt := range []float64{0.04, 0.02, 0.01} {
		if ratio := spread(dt) / spread(dt/2); !near(ratio, 4, 0.25) {
			t.Errorf("step %g ps: the error falls by the factor %.2f, want about 4", dt, ratio)
		}
	}
}

func TestStart(t *testing.T) {
	b := Argon()
	if len(b.X) != 108 || !near(b.Order(), 1, 1e-12) {
		t.Errorf("%d balls with the order %g", len(b.X), b.Order())
	}
	b.Push(400, 1)
	if _, kelvin := b.Motion(); !near(kelvin, 400, 1e-9) {
		t.Errorf("the push gives %g K", kelvin)
	}
	// in a crystal of this kind a ball has 12 neighbours at 0.41 nm, and 6, 24 and 12 more up to 0.82 nm
	if n := b.Shells(0.41); n[0] != 54*12 || n[1] != 54*42 {
		t.Errorf("%d pairs in the first shells, want 648 and 2268", n)
	}
	whole := 0.0
	for k := 0; k < 10; k++ {
		whole += b.Chance(float64(k)*0.1, float64(k+1)*0.1)
	}
	if want := 108 / 2.0 * 21.25 * 4 / 3 * math.Pi; !near(whole, want, 1e-6) {
		t.Errorf("chance gives %g pairs in 1 nm, want %g", whole, want)
	}
}

// The numbers are from data/Q2/argon-108/extract/first-run.csv, which was made by the
// separate Python program raw/run.py with the same seed.
func TestAgainstPython(t *testing.T) {
	b := Argon()
	b.Push(400, 1)
	u := b.Forces()
	want := map[int][3]float64{0: {-597.987, 533.789, 1}, 10: {-419.151, 354.917, 0.832}, 20: {-351.200, 286.764, 0.623}}
	for k := 0; k <= 20; k++ {
		if w, ok := want[k]; ok {
			motion, _ := b.Motion()
			if !near(u, w[0], 0.001) || !near(motion, w[1], 0.001) || !near(b.Order(), w[2], 0.0006) {
				t.Errorf("step %d: %.3f %.3f %.3f, want %v", k, u, motion, b.Order(), w)
			}
		}
		u = b.Step(0.01)
	}
}
