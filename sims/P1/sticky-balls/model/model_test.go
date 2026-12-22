package model

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"testing"
)

var sigma = math.Pow(2, -1./6) // the distance at which the energy is zero, in units of the lowest point

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s is %.8g, want %.8g +- %.2g", what, got, want, tol)
	}
}

// The valley has its bottom at 1 with the depth 1, and there push and pull are equal.
func TestValley(t *testing.T) {
	e, push, pull := Pair(1)
	if e != -1 || push != 12 || pull != 12 {
		t.Errorf("at the bottom: %g, %g, %g", e, push, pull)
	}
	e, _, _ = Pair(sigma * sigma)
	near(t, "the energy at sigma", e, 0, 1e-12)
	e, _, _ = Pair(4)
	near(t, "the part of the depth at twice the distance", -e, 1./32, 3e-4) // the 3 percent of the text
	// What a pair adds to the pressure is -r dE/dr.
	for _, r := range []float64{0.85, 0.95, 1.1, 1.7} {
		const h = 1e-5
		hi, _, _ := Pair((r + h) * (r + h))
		lo, _, _ := Pair((r - h) * (r - h))
		_, push, pull := Pair(r * r)
		near(t, "the slope", push-pull, -r*(hi-lo)/(2*h), 1e-6*(push+pull))
	}
}

// exact is the second virial coefficient as a series in the temperature, in cubes for each atom, and its two parts. The
// parts come from the change of each term when the wall or the pull alone gets stronger.
func exact(heat float64) (push, pull float64) {
	c := -2 * math.Pi / 3 * sigma * sigma * sigma
	fact := 1.0
	for n := range 80 {
		if n > 0 {
			fact *= float64(n)
		}
		term := c * math.Pow(2, float64(n)-1.5) / fact * math.Gamma(float64(2*n-1)/4) * math.Pow(heat, -float64(2*n+1)/4)
		// The term goes with wall^((1-2n)/4) pull^n. A pair of the wall counts four times for each power, one of the pull twice.
		push += term * float64(1-2*n)
		pull -= term * 2 * float64(n)
	}
	return push, pull
}

func TestThin(t *testing.T) {
	for _, heat := range []float64{0.7, 1, 1.5, 2.5, 3.418, 5, 20} {
		p, q := Thin(heat)
		x, y := exact(heat)
		near(t, fmt.Sprintf("the pushes at %g", heat), p, x, 1e-8*x)
		near(t, fmt.Sprintf("the pulls at %g", heat), q, y, 1e-8*y)
	}
	near(t, "the temperature where they cancel", Cancel(), 3.417928, 1e-6)
	near(t, "the same for argon", Cancel()*Depth/R, 489.19, 0.01)
}

// Argon as measured, from the equation of state in the NIST Chemistry WebBook: (pV/RT - 1) V at 1 bar, in mL/mol. The
// valley of the text is 1.6 times too sticky at 300 K. A valley of 0.990 kJ/mol at 381.5 pm, which we fitted to the
// values at 300 and 500 K, gives the others too.
func TestArgon(t *testing.T) {
	thin := func(v Valley, kelvin float64) float64 {
		p, q := Thin(v.Heat(kelvin))
		return 1000 * (p - q) * v.Cube()
	}
	for _, x := range [][2]float64{{200, -47.77}, {250, -27.47}, {300, -15.00}, {350, -6.61}, {400, -0.63}, {450, 3.83}, {500, 7.26}, {600, 12.17}, {700, 15.47}} {
		near(t, fmt.Sprintf("the fitted valley at %g K", x[0]), thin(Valley{0.990, 381.5}, x[0]), x[1], 0.9)
	}
	near(t, "the valley of the text at 300 K", thin(Valley{Depth, Bottom}, 300), -26.2, 0.1)
}

func config(t *testing.T) (places [][3]float64, side float64) {
	t.Helper()
	f, err := os.Open("testdata/nist-30.txt")
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	r := bufio.NewReader(f)
	var n int
	var y, z float64
	if _, err := fmt.Fscan(r, &side, &y, &z, &n); err != nil {
		t.Fatal(err)
	}
	for range n {
		var k int
		var p [3]float64
		if _, err := fmt.Fscan(r, &k, &p[0], &p[1], &p[2]); err != nil {
			t.Fatal(err)
		}
		for i := range p {
			p[i] *= sigma
		}
		places = append(places, p)
	}
	return places, side * sigma
}

// The sample of 30 atoms of the NIST Standard Reference Simulation Website, with the energy and the virial that the page
// gives, and with its energy for the pairs beyond the cut.
func TestReference(t *testing.T) {
	for _, x := range []struct{ cut, energy, virial, far float64 }{{3, -16.790, -46.249, -0.54517}, {4, -17.060, -47.869, -0.23008}} {
		places, side := config(t)
		b := At(places, side, 1, x.cut*sigma)
		near(t, "the energy", b.Energy, x.energy, 6e-4)
		near(t, "the virial", b.Push-b.Pull, x.virial, 6e-4)
		near(t, "the energy beyond the cut", b.Hold()*30-b.Energy, x.far, 6e-6)
	}
	near(t, "the reach", Reach, 3*sigma, 1e-9)
}

// After many moves the sums that the game keeps agree with a new count of all pairs.
func TestSums(t *testing.T) {
	b, err := New(100, 2, 1.5, 1, 1)
	if err != nil {
		t.Fatal(err)
	}
	b.Settle(200)
	for range 500 {
		b.Round()
	}
	e, v, w := b.Energy, b.Push, b.Pull
	b.count()
	near(t, "the energy", e, b.Energy, 1e-8*math.Abs(b.Energy))
	near(t, "the pushes", v, b.Push, 1e-8*b.Push)
	near(t, "the pulls", w, b.Pull, 1e-8*b.Pull)
	for _, p := range b.Places {
		for _, x := range p {
			if x < 0 || x >= b.Side {
				t.Fatalf("an atom at %g in a box of %g", x, b.Side)
			}
		}
	}
}

// Two atoms in a box: the exact mean over all places, by a sum over a fine grid, against the game.
func TestTwoAtoms(t *testing.T) {
	const side, heat, cells = 3.0, 1.2, 150
	var all, push, pull float64
	for i := range cells {
		for j := range cells {
			for k := range cells {
				var rr float64
				for _, c := range [3]int{i, j, k} {
					d := side / 2 * (float64(c) + 0.5) / cells
					rr += d * d
				}
				if rr >= side*side/4 {
					all++
					continue
				}
				e, p, q := Pair(rr)
				b := math.Exp(-e / heat)
				all, push, pull = all+b, push+b*p, pull+b*q
			}
		}
	}
	b, err := New(2, side*side*side/2, heat, 3, 1)
	if err != nil {
		t.Fatal(err)
	}
	b.Settle(1000)
	dp, dq := b.Parts() // the part beyond the cut, which the sum over the grid does not have
	dp, dq = dp-b.Push/(6*heat), dq-b.Pull/(6*heat)
	r := b.Read(1000000)
	near(t, "pV/RT", r.Z, 1+(push-pull)/all/(6*heat)+dp-dq, 4*r.ErrZ+1e-4)
	near(t, "the pulls", r.Pull, pull/all/(6*heat)+dq, 0.02*r.Pull)
}

// The coexistence of liquid and vapour, from the NIST Standard Reference Simulation Website: density, pressure and
// energy for each atom, in units of sigma and the depth, with the same cut at 3 sigma.
func TestCoexistence(t *testing.T) {
	if testing.Short() {
		t.Skip("long")
	}
	for _, x := range []struct{ heat, density, pressure, energy, tolZ, tolE float64 }{
		{0.85, 9.6404e-3, 7.6357e-3, -0.10193, 0, 0},
		{1.1, 5.5061e-2, 4.6010e-2, -0.49332, 0, 0.006},  // 256 atoms, where the number changes on the page: see TestChangingNumber
		{0.85, 0.77681, 7.6357e-3, -5.5179, 0.02, 0.005}, // 256 atoms, where the page has about 400
		{1.1, 0.64075, 4.6010e-2, -4.4304, 0.02, 0.005},
	} {
		x := x
		t.Run(fmt.Sprintf("%g at %g", x.density, x.heat), func(t *testing.T) {
			t.Parallel()
			b, err := New(256, 1/(x.density*math.Sqrt2), x.heat, 7, 1)
			if err != nil {
				t.Fatal(err)
			}
			b.Settle(1000)
			r := b.Read(6000)
			near(t, "pV/RT", r.Z, x.pressure/(x.density*x.heat), 4*r.ErrZ+x.tolZ)
			near(t, "the energy", r.Hold, x.energy, 4*r.ErrH+x.tolE)
			t.Logf("pV/RT %.4f +- %.4f, NIST %.4f; energy %.4f +- %.4f, NIST %.4f", r.Z, r.ErrZ, x.pressure/(x.density*x.heat), r.Hold, r.ErrH, x.energy)
		})
	}
}

// The page has the vapour at 1.1 in a small cube of side 8 sigma, where the number of atoms changes. Its energy is an
// average over all numbers. So this test plays boxes with 0, 1, 2, ... atoms in such a cube, finds the weight of each number
// from the work to put one more atom in (Widom), and takes the average at the density of the page.
func TestChangingNumber(t *testing.T) {
	if testing.Short() {
		t.Skip("long")
	}
	const heat, mean, most, rounds = 1.1, 5.5061e-2 * 512, 75, 3000
	volume := 512 * sigma * sigma * sigma
	c3 := Reach * Reach * Reach
	tail := 2 * math.Pi / volume * (1/(9*c3*c3*c3) - 2/(3*c3)) // times n * n: the pairs beyond the cut
	weight := make([]float64, most+1)                          // the logarithm
	hold := make([]float64, most+1)
	weight[1] = math.Log(volume) - tail/heat
	hold[1] = tail
	for n := 1; n < most; n++ {
		b, err := New(n, volume/float64(n), heat, 3, uint64(n))
		if err != nil {
			t.Fatal(err)
		}
		b.Settle(1000)
		hold[n] = 0
		sum, tries := 0.0, max(4, n/2)
		for range rounds {
			b.Round()
			hold[n] += float64(n) * b.Hold() / rounds
			for range tries {
				e, _, _ := b.one(-1, [3]float64{b.Side * b.draw(), b.Side * b.draw(), b.Side * b.draw()}, 0)
				sum += math.Exp(-(e + tail*float64(2*n+1)) / heat)
			}
		}
		weight[n+1] = weight[n] + math.Log(volume/float64(n+1)*sum/float64(rounds*tries))
	}
	average := func(push float64) (number, energy, all, last float64) {
		for n := range most {
			w := math.Exp(weight[n] + push*float64(n))
			number, energy, all, last = number+w*float64(n), energy+w*hold[n], all+w, w
		}
		return number / all, energy / number, all, last / all
	}
	lo, hi := -10.0, 2.0
	for range 60 {
		if number, _, _, _ := average((lo + hi) / 2); number < mean {
			lo = (lo + hi) / 2
		} else {
			hi = (lo + hi) / 2
		}
	}
	_, energy, all, last := average(lo)
	pressure := heat * math.Log(all) / 512
	near(t, "the energy", energy, -0.49332, 0.004)
	near(t, "the pressure", pressure, 4.6010e-2, 2e-4)
	t.Logf("energy %.5f, NIST -0.49332; pressure %.6f, NIST 0.046010; the weight of %d atoms is %.1e", energy, pressure, most-1, last)
}

// Argon at 100 bar, from the same equation of state in the NIST Chemistry WebBook, against the game with the fitted
// valley. The room for a mole goes in, and pV/RT comes out.
func TestPressed(t *testing.T) {
	v := Valley{0.990, 381.5}
	for i, x := range [][3]float64{{300, 0.23834949, 0.95556}, {400, 0.33448907, 1.00575}, {600, 0.51198205, 1.02629}} {
		b, err := New(108, x[1]/v.Cube(), v.Heat(x[0]), 11, uint64(i))
		if err != nil {
			t.Fatal(err)
		}
		b.Settle(500)
		r := b.Read(10000)
		near(t, fmt.Sprintf("pV/RT at %g K", x[0]), r.Z, x[2], 4*r.ErrZ+0.003)
		t.Logf("%g K: %.4f +- %.4f, measured %.4f", x[0], r.Z, r.ErrZ, x[2])
	}
}

func TestBad(t *testing.T) {
	for _, v := range []Valley{{0, 376}, {1, 10}, {math.NaN(), 376}, {1, math.Inf(1)}} {
		if v.Check() == nil {
			t.Errorf("%v is taken", v)
		}
	}
	for _, x := range [][3]float64{{0, 5, 1}, {1001, 5, 1}, {10, 0.5, 1}, {10, 5, 0.2}, {10, math.NaN(), 1}, {10, 5, math.NaN()}} {
		if _, err := New(int(x[0]), x[1], x[2], 1, 1); err == nil {
			t.Errorf("%v is taken", x)
		}
	}
}
