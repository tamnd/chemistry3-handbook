package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func paper() Clock { return Clock{C0, M0, K0, K1} }

// The faster the fast step, the closer the switch comes to the formula of the paper; from k1/k0 = 10^4 it is within
// 1 percent.
func TestSwitchFormula(t *testing.T) {
	last := math.Inf(1)
	for _, ratio := range []float64{1e2, 1e3, 1e4, 1e5, 1e6} {
		c := paper()
		c.K1 = ratio * c.K0
		got, err := c.Switch()
		if err != nil {
			t.Fatal(err)
		}
		e := math.Abs(got/c.Formula() - 1)
		t.Logf("k1/k0 = %g: %.3f s, the formula gives %.3f s, %.2f %%", ratio, got, c.Formula(), 100*e)
		if e >= last {
			t.Errorf("k1/k0 = %g: the distance to the formula does not fall", ratio)
		}
		if ratio >= 1e4 && e > 0.01 {
			t.Errorf("k1/k0 = %g: %.2f %% from the formula, want at most 1", ratio, 100*e)
		}
		last = e
	}
}

// Iodine atoms and vitamin C are conserved, and before the switch the iodine has the small steady value k0 m^2/(k1 c).
func TestCurve(t *testing.T) {
	c := paper()
	times := []float64{0, 1, 30, 60, 90, 120, 150, 300}
	y, err := c.Curve(times)
	if err != nil {
		t.Fatal(err)
	}
	for i, v := range y {
		if m := v[Iodide] + 2*v[Iodine]; math.Abs(m-M0) > 1e-11 {
			t.Errorf("t = %g: %.13g iodine atoms, want %g", times[i], m, M0)
		}
		if s := v[VitaminC] + v[Used]; math.Abs(s-C0) > 1e-11 {
			t.Errorf("t = %g: %.13g vitamin C, want %g", times[i], s, C0)
		}
	}
	for _, i := range []int{2, 3} {
		want := K0 * y[i][Iodide] * y[i][Iodide] / (K1 * y[i][VitaminC])
		if math.Abs(y[i][Iodine]/want-1) > 0.01 {
			t.Errorf("t = %g: iodine %.3e, the steady value is %.3e", times[i], y[i][Iodine], want)
		}
	}
	// Long after the switch only the slow step runs, so 1/[I-] rises by 2 k0 for each second.
	if got := 1/y[7][Iodide] - 1/y[6][Iodide]; math.Abs(got/(2*K0*150)-1) > 1e-6 {
		t.Errorf("1/[I-] rises by %.8g from 150 s to 300 s, want %.8g", got, 2*K0*150)
	}
}

// The switch of single molecules has the mean and the variance of a sum of n exponential times when the fast step is
// very fast.
func TestLawOfTheSwitch(t *testing.T) {
	c := paper()
	c.K1 = 1e9 * c.K0
	const runs = 4000
	for _, n := range []int{1, 5, 20, 80} {
		var s stat.Sample
		for r := range runs {
			x, err := c.RunSwitch(n, 7, uint64(r))
			if err != nil {
				t.Fatal(err)
			}
			s.Add(x)
		}
		mean, sd := c.Law(n)
		// The sum of n exponential times has the fourth moment (3 + 6/n) sd^4.
		errVar := sd * sd * math.Sqrt((2+6/float64(n))/runs)
		t.Logf("%d molecules: %.2f +- %.2f s, the law gives %.2f +- %.2f", n, s.Mean(), s.SD(), mean, sd)
		if d := math.Abs(s.Mean() - mean); d > 4*sd/math.Sqrt(runs) {
			t.Errorf("%d molecules: the mean is %.3f s, want %.3f", n, s.Mean(), mean)
		}
		if d := math.Abs(s.Var() - sd*sd); d > 4*errVar {
			t.Errorf("%d molecules: the variance is %.3f, want %.3f", n, s.Var(), sd*sd)
		}
	}
}

// The mean of many runs meets the smooth curve as the number of molecules grows.
func TestMeanMeetsCurve(t *testing.T) {
	c := paper()
	times := make([]float64, 13)
	for i := range times {
		times[i] = 25 * float64(i)
	}
	smooth, err := c.Curve(times)
	if err != nil {
		t.Fatal(err)
	}
	last := math.Inf(1)
	for _, n := range []int{10, 100, 1000} {
		runs := 20000 / n
		sum := make([]float64, len(times))
		for r := range runs {
			y, err := c.Run(n, 11, uint64(r), times)
			if err != nil {
				t.Fatal(err)
			}
			for i := range times {
				sum[i] += float64(y[i][Iodine]) / c.Size(n) / float64(runs)
			}
		}
		worst := 0.0
		for i := range times {
			worst = math.Max(worst, math.Abs(sum[i]-smooth[i][Iodine]))
		}
		t.Logf("%d molecules, %d runs: the mean is within %.3f mmol/L", n, runs, worst)
		if worst > last {
			t.Errorf("%d molecules: the distance %.3f does not fall", n, worst)
		}
		last = worst
	}
	if last > 0.03 {
		t.Errorf("with 1000 molecules the mean is %.3f mmol/L from the curve, want at most 0.03", last)
	}
}

// Run and RunSwitch with the same seed follow the same box.
func TestRunAndSwitch(t *testing.T) {
	c := paper()
	for r := range uint64(20) {
		at, err := c.RunSwitch(20, 2019, r)
		if err != nil {
			t.Fatal(err)
		}
		y, err := c.Run(20, 2019, r, []float64{50, at * (1 - 1e-9), at})
		if err != nil {
			t.Fatal(err)
		}
		if y[1][Iodine] >= y[1][VitaminC] || y[2][Iodine] < y[2][VitaminC] {
			t.Errorf("run %d: %v before and %v at the switch, %.2f s", r, y[1], y[2], at)
		}
	}
}

func TestErrors(t *testing.T) {
	bad := paper()
	bad.K0 = 0
	if _, err := bad.Switch(); err == nil {
		t.Error("k0 = 0: no error")
	}
	if _, err := bad.Curve([]float64{0, 1}); err == nil {
		t.Error("k0 = 0: no error from Curve")
	}
	if _, err := paper().Run(0, 1, 1, []float64{1}); err == nil {
		t.Error("no molecules: no error")
	}
	few := paper()
	few.M0 = 0.1
	if _, err := few.Run(5, 1, 1, []float64{1}); err == nil {
		t.Error("no pair of ions: no error")
	}
}
