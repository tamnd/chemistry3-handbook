package model

import (
	"math"
	"testing"
)

// The total energy, its four parts, and the levels in hartree: S. Kotochigova, Z. H. Levine, E. L. Shirley, M. D. Stiles and
// C. W. Clark, Atomic Reference Data for Electronic Structure Calculations, NIST SRD 141, the columns LDA (no spin) and LSD.
// For each room the LSD levels are those of the spin up and the spin down.
var nist = []struct {
	z, count                    int
	spin                        bool
	total, kin, push, pull, gas float64
	levels                      [][2]float64
}{
	{2, 2, false, -2.834836, 2.767922, 1.996120, -6.625564, -0.973314, [][2]float64{{-0.570425}}},
	{2, 1, true, -1.941703, 1.923780, 0.609461, -3.922578, -0.552365, [][2]float64{{-1.510389}}},
	{3, 3, false, -7.335195, 7.237484, 3.990755, -16.911041, -1.652393, [][2]float64{{-1.878564}, {-0.105540}}},
	{3, 3, true, -7.343957, 7.249892, 4.009258, -16.937918, -1.665189, [][2]float64{{-1.874926, -1.867175}, {-0.116305}}},
	{3, 2, true, -7.142818, 7.056785, 3.243781, -15.912805, -1.530579, [][2]float64{{-2.190276, -2.190276}}},
	{7, 7, false, -54.025016, 53.731727, 25.799845, -127.416229, -6.140359, [][2]float64{{-14.011501}, {-0.676151}, {-0.266297}}},
	{7, 7, true, -54.136799, 53.861177, 26.005085, -127.717840, -6.285222, [][2]float64{{-13.995697, -13.930559}, {-0.720760, -0.561354}, {-0.308848}}},
	{7, 6, true, -53.585407, 53.331119, 22.264481, -123.346206, -5.834802, [][2]float64{{-14.638586, -14.584171}, {-1.231480, -1.100563}, {-0.813149}}},
	{8, 8, false, -74.473077, 74.116881, 36.331102, -177.152578, -7.768482, [][2]float64{{-18.758245}, {-0.871362}, {-0.338381}}},
	{8, 8, true, -74.527410, 74.178813, 36.409873, -177.279326, -7.836770, [][2]float64{{-18.766963, -18.713693}, {-0.915554, -0.801638}, {-0.381133, -0.272349}}},
	{8, 7, true, -74.016721, 73.713233, 31.870938, -172.097079, -7.503813, [][2]float64{{-19.451154, -19.358443}, {-1.512772, -1.307629}, {-0.971964}}},
	{11, 11, false, -161.440060, 160.896571, 79.732497, -388.546372, -13.522757, [][2]float64{{-37.719975}, {-2.063401}, {-1.060636}, {-0.103415}}},
	{11, 11, true, -161.447625, 160.907255, 79.784904, -388.606022, -13.533763, [][2]float64{{-37.715426, -37.714108}, {-2.059478, -2.057467}, {-1.057062, -1.054327}, {-0.113205}}},
	{11, 10, true, -161.250340, 160.718955, 76.774839, -385.344451, -13.399684, [][2]float64{{-38.005004, -38.005004}, {-2.347376, -2.347376}, {-1.343362, -1.343362}}},
	{18, 18, true, -525.946195, 524.969812, 231.458124, -1253.131982, -29.242149, [][2]float64{{-113.800134, -113.800134}, {-10.794172, -10.794172}, {-8.443439, -8.443439}, {-0.883384, -0.883384}, {-0.382330, -0.382330}}},
	{18, 17, true, -525.360439, 524.415343, 222.931863, -1243.864822, -28.842824, [][2]float64{{-114.323636, -114.315081}, {-11.306779, -11.297743}, {-8.958583, -8.947394}, {-1.355033, -1.317092}, {-0.832895, -0.797921}}},
	{36, 36, false, -2750.147940, 2747.813142, 1171.723688, -6577.865761, -91.819009, [][2]float64{{-509.982989}, {-66.285953}, {-60.017328}, {-9.315192}, {-7.086634}, {-3.074109}, {-0.820574}, {-0.346340}}},
	{36, 35, true, -2749.623528, 2747.318006, 1156.508957, -6561.991528, -91.458964, [][2]float64{{-510.426804, -510.423681}, {-66.725525, -66.723445}, {-60.457885, -60.454961}, {-9.752932, -9.748792}, {-7.524553, -7.519930}, {-3.511972, -3.506474}, {-1.233236, -1.204019}, {-0.736999, -0.709367}}},
}

func TestNIST(t *testing.T) {
	worst := 0.0
	for _, x := range nist {
		a, err := Solve(x.z, x.count, x.spin)
		if err != nil {
			t.Fatal(err)
		}
		near := func(what string, got, want float64) {
			d := math.Abs(got - want)
			worst = math.Max(worst, d)
			if d > 2e-6 {
				t.Errorf("%d protons, %d electrons, spin %v: %s is %.6f, want %.6f", x.z, x.count, x.spin, what, got, want)
			}
		}
		near("the total", a.Total(), x.total)
		near("kinetic", a.Kinetic, x.kin)
		near("push", a.Push, x.push)
		near("pull", a.Pull, x.pull)
		near("gas", a.Gas, x.gas)
		if len(a.Rooms) != len(x.levels) {
			t.Fatalf("%d rooms, want %d", len(a.Rooms), len(x.levels))
		}
		for i, l := range x.levels {
			near(a.Rooms[i].Name()+" up", a.Level[i][0], l[0])
			if l[1] != 0 {
				near(a.Rooms[i].Name()+" down", a.Level[i][1], l[1])
			}
		}
		t.Logf("%d protons, %d electrons: %d rounds", x.z, x.count, a.Rounds)
	}
	t.Logf("the largest difference to NIST is %.1e hartree", worst)
}

// One electron in the bare pull of z protons: the levels are -z^2/(2n^2), and the mean distance is (3n^2 - l(l+1))/(2z).
func TestBareNucleus(t *testing.T) {
	for _, z := range []int{1, 11, 36} {
		g := NewGrid(z, Step)
		v := make([]float64, len(g.R))
		for i, r := range g.R {
			v[i] = -float64(z) / r
		}
		for n := 1; n <= 4; n++ {
			for l := 0; l < n && l < 3; l++ {
				if z == 1 && n > 3 {
					continue // the cloud does not fit on a grid for atoms
				}
				e, u := g.orbital(v, n, l, -1)
				want := -float64(z*z) / float64(2*n*n)
				if math.Abs(e/want-1) > 1e-7 {
					t.Errorf("%d protons, n = %d, l = %d: %.9f, want %.9f", z, n, l, e, want)
				}
				mean := g.sum(func(i int) float64 { return u[i] * u[i] * g.R[i] })
				far := float64(3*n*n-l*(l+1)) / float64(2*z)
				if math.Abs(mean/far-1) > 1e-5 {
					t.Errorf("%d protons, n = %d, l = %d: mean distance %.6f, want %.6f", z, n, l, mean, far)
				}
			}
		}
	}
}

// The clouds hold all the electrons, the charge that is left goes from Z to the charge of the ion plus one, and the
// climb against it agrees with the energies of the whole atom.
func TestClouds(t *testing.T) {
	for _, x := range [][2]int{{5, 1}, {3, 2}, {11, 11}, {17, 16}, {36, 36}} {
		a, err := Solve(x[0], x[1], true)
		if err != nil {
			t.Fatal(err)
		}
		if all := a.nearer[len(a.nearer)-1]; math.Abs(all-float64(x[1])) > 1e-9 {
			t.Errorf("%v: the clouds hold %.10f electrons", x, all)
		}
		for i := range a.Rooms {
			if q := a.Left(i, 1e-9); math.Abs(q-float64(x[0])) > 1e-9 {
				t.Errorf("%v: %g left at the nucleus", x, q)
			}
			if q := a.Left(i, 59); math.Abs(q-float64(x[0]-x[1]+1)) > 1e-9 {
				t.Errorf("%v: %g left far away", x, q)
			}
		}
		// Alone, an electron climbs against the nucleus. Two equal clouds climb against it and against each other.
		if x[1] <= 2 {
			want := -a.Pull/float64(x[1]) - float64(x[1]-1)*a.Push/2
			if got := a.Climb(0); math.Abs(got/want-1) > 1e-4 {
				t.Errorf("%v: the climb is %.6f, want %.6f", x, got, want)
			}
		}
	}
}

// Half the step of the grid changes the energy of sodium by less than a millionth of a hartree.
func TestStep(t *testing.T) {
	a, err := SolveOn(11, 11, true, Step)
	if err != nil {
		t.Fatal(err)
	}
	b, err := SolveOn(11, 11, true, Step/2)
	if err != nil {
		t.Fatal(err)
	}
	if d := math.Abs(a.Total() - b.Total()); d > 1e-6 {
		t.Errorf("the energy moves by %.1e hartree", d)
	}
	// The page takes twice the step.
	c, err := SolveOn(11, 11, true, 2*Step)
	if err != nil {
		t.Fatal(err)
	}
	if d := math.Abs(c.Total() - b.Total()); d > 1e-6 {
		t.Errorf("with twice the step the energy moves by %.1e hartree", d)
	}
	t.Logf("steps of %g, %g and %g: %.7f, %.7f and %.7f hartree", Step/2, Step, 2*Step, b.Total(), a.Total(), c.Total())
}

// The measured prices of the first electrons of H to Ca in eV: NIST Atomic Spectra Database, version 5.12 (kramida2024),
// the numbers of figs/P1/_p1_08.py. The model is good to 5 percent. With spin the price falls from nitrogen to oxygen, and
// without spin it does not. From beryllium to boron it falls in both.
func TestMeasured(t *testing.T) {
	measured := []float64{0, 13.598435, 24.587389, 5.391715, 9.322699, 8.298019, 11.260288, 14.53413, 13.618055, 17.42282,
		21.564541, 5.139077, 7.646236, 5.985769, 8.15168, 10.486686, 10.360017, 12.967633, 15.759612, 4.340664, 6.113155}
	price := func(z int, spin bool) float64 {
		p, err := Prices(z, 1, spin)
		if err != nil {
			t.Fatal(err)
		}
		return p[0]
	}
	for z := 1; z <= 20; z++ {
		if p := price(z, true); math.Abs(p/measured[z]-1) > 0.05 {
			t.Errorf("%s: %.2f eV, measured %.2f", Symbols[z], p, measured[z])
		}
	}
	if !(price(8, true) < price(7, true)) || !(price(8, false) > price(7, false)) {
		t.Error("the step from nitrogen to oxygen does not hang on the spin")
	}
	if !(price(5, true) < price(4, true)) || !(price(5, false) < price(4, false)) {
		t.Error("the step from beryllium to boron is lost")
	}
}

func TestConfig(t *testing.T) {
	text := func(z, count int) string {
		rooms, err := Config(z, count)
		if err != nil {
			t.Fatal(err)
		}
		s, sum := "", 0
		for _, r := range rooms {
			s += r.Name() + string(rune('0'+r.Count/10)) + string(rune('0'+r.Count%10)) + " "
			sum += r.Count
		}
		if sum != count {
			t.Errorf("%d protons: %d electrons, want %d", z, sum, count)
		}
		return s
	}
	for _, x := range []struct {
		z, count int
		want     string
	}{
		{11, 11, "1s02 2s02 2p06 3s01 "}, {11, 10, "1s02 2s02 2p06 "}, {24, 24, "1s02 2s02 2p06 3s02 3p06 3d05 4s01 "},
		{29, 29, "1s02 2s02 2p06 3s02 3p06 3d10 4s01 "}, {26, 24, "1s02 2s02 2p06 3s02 3p06 3d06 "}, {36, 1, "1s01 "},
	} {
		if got := text(x.z, x.count); got != x.want {
			t.Errorf("%d protons, %d electrons: %q, want %q", x.z, x.count, got, x.want)
		}
	}
	for _, x := range [][2]int{{0, 0}, {37, 37}, {3, 0}, {3, 4}} {
		if _, err := Config(x[0], x[1]); err == nil {
			t.Errorf("%v: no error", x)
		}
	}
	for _, k := range []int{0, 4} {
		if _, err := Prices(3, k, true); err == nil {
			t.Errorf("%d electrons of lithium: no error", k)
		}
	}
}

// The last electron of all: nobody is there to push. The model lets it push itself a little, and the price stays within
// 5 percent of the exact one, 13.606 eV times Z^2.
func TestLastElectron(t *testing.T) {
	for _, z := range []int{1, 11, 36} {
		a, err := Solve(z, 1, true)
		if err != nil {
			t.Fatal(err)
		}
		if p := -a.Total() * Hartree / (Rydberg * float64(z*z)); math.Abs(p-1) > 0.05 {
			t.Errorf("%d protons: %.4f of the exact price", z, p)
		}
	}
}
