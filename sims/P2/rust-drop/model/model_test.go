package model

import (
	"math"
	"testing"
)

// The drop of the text: 8 mm wide, with an angle of 45 degrees at the rim.
func standard() Drop {
	return Drop{Radius: 4e-3, Height: 4e-3 * math.Tan(math.Pi/8), Oxygen: 0.28, D: 2.0e-9, Rate: 5.9e-4, Salt: 100, Film: 0.01, Rings: 80, Layers: 16}
}

func start(t *testing.T, d Drop) *State {
	t.Helper()
	s, err := d.Start()
	if err != nil {
		t.Fatal(err)
	}
	return s
}

// run goes to the time end in n steps that grow.
func run(t *testing.T, d Drop, end float64, n int) *State {
	t.Helper()
	s := start(t, d)
	for k := 1; k <= n; k++ {
		if err := s.Step(end*math.Pow(float64(k)/float64(n), 3) - s.Time); err != nil {
			t.Fatal(err)
		}
	}
	return s
}

// bessel is I0, from its series.
func bessel(x float64) float64 {
	sum, term := 1.0, 1.0
	for k := 1.0; term > 1e-17*sum; k++ {
		term *= x * x / (4 * k * k)
		sum += term
	}
	return sum
}

// Below a tight cover the oxygen comes in at the edge only. In a layer with almost no height it is I0(r/l)/I0(a/l), with l = sqrt(D h / rate).
func TestBessel(t *testing.T) {
	d := standard()
	d.Shape, d.Height, d.Layers, d.Rate = Gap, 4e-6, 1, 1e-6
	l := math.Sqrt(d.D * d.Height / d.Rate)
	l0 := d.Radius / 4
	d.Rate *= l * l / (l0 * l0) // the edge is four such lengths from the middle
	last := 0.0
	for _, n := range []int{20, 40, 80, 160} {
		d.Rings = n
		s := start(t, d)
		at, _ := s.Rest(d.Rate)
		worst := 0.0
		for i, r := range s.R {
			want := bessel(r/l0) / bessel(4)
			worst = max(worst, math.Abs(at[i]/want-1))
		}
		if n == 80 && worst > 0.01 {
			t.Errorf("%d rings: %.2g away from the function of Bessel", n, worst)
		}
		if f := last / worst; last > 0 && math.Abs(f-4) > 0.3 {
			t.Errorf("%d rings: the error is divided by %.2f, want 4", n, f)
		}
		last = worst
	}
}

// A long drop whose metal takes all oxygen has an exact solution: the flow at x is that through a flat layer of angle*(a*a-x*x)/(2*a).
// The figure of the text uses it: 2.3 times the middle at 3 mm, and 5.3 times at 3.6 mm.
func TestLongDrop(t *testing.T) {
	d := standard()
	d.Long = true
	s := start(t, d)
	_, got := s.Rest(1)
	for i, x := range s.R {
		if x > 0.92*d.Radius {
			break
		}
		want := d.D * d.Oxygen * 2 * d.Radius / (math.Pi / 4 * (d.Radius*d.Radius - x*x))
		if math.Abs(got[i]/want-1) > 0.004 {
			t.Errorf("%.2f mm: %.4g mol/(m2 s), want %.4g", x*1000, got[i], want)
		}
	}
}

// A film of 1 mm: the estimate of the text, and the way to it, for which the exact solution is a series.
func TestFilm(t *testing.T) {
	d := standard()
	d.Shape, d.Height, d.Rings, d.Layers = Film, 1e-3, 2, 40
	s := start(t, d)
	_, got := s.Rest(1)
	if math.Abs(got[0]/5.6e-7-1) > 1e-4 {
		t.Errorf("%.4g mol/(m2 s) through the film, want 5.6e-7", got[0])
	}
	k := []float64{1, 1, 1}
	time, step := 0.0, 0.5
	for range 1200 {
		s.Oxygen = s.diffuse(k, step)
		time += step
		if time != 50 && time != 200 && time != 600 {
			continue
		}
		want := 1.0
		for n := 1.0; n < 50; n++ {
			want += 2 * math.Exp(-n*n*math.Pi*math.Pi*d.D*time/(d.Height*d.Height))
		}
		if got := s.Oxygen[0] * d.Oxygen / 5.6e-7; math.Abs(got/want-1) > 0.005 {
			t.Errorf("after %g s: %.4f of the last flow, want %.4f", time, got, want)
		}
	}
}

// The iron gives what the oxygen takes, and all iron is either rust or in the water.
func TestBalance(t *testing.T) {
	for _, d := range []func(*Drop){func(*Drop) {}, func(d *Drop) { d.Salt = 1 }, func(d *Drop) { d.Film = 1 }, func(d *Drop) { d.Long = true }, func(d *Drop) { d.Shape = Gap }} {
		x := standard()
		d(&x)
		s := run(t, x, 3600, 60)
		if a, b := s.Total(s.Take), s.Total(s.Give); math.Abs(a/b-1) > 1e-9 {
			t.Errorf("%+v: the oxygen takes %g A and the iron gives %g A", x, a, b)
		}
		sum, all, water := 0.0, 0.0, 0.0
		for i, e := range s.Excess {
			sum += s.volume[i] * e
			all += s.volume[i] * math.Abs(e)
			water += s.volume[i] * max(0, -e) / 2
			if s.Rust[i] < 0 {
				t.Errorf("%+v: less than no rust at %g m", x, s.R[i])
			}
		}
		if math.Abs(sum) > 1e-7*all {
			t.Errorf("%+v: OH- and iron ions do not balance: %g of %g mol", x, sum, all)
		}
		if gone, rust := s.Total(s.Gone), s.Total(s.Rust); math.Abs((rust+water)/gone-1) > 1e-7 {
			t.Errorf("%+v: %g mol of iron gone, %g fallen and %g in the water", x, gone, rust, water)
		}
	}
}

// Without the film and with much salt all places give the same. With almost no salt each place gives what it takes.
func TestSalt(t *testing.T) {
	d := standard()
	d.Film, d.Salt = 1, 1e6
	s := run(t, d, 600, 20)
	for i, g := range s.Give {
		if math.Abs(g/s.Give[0]-1) > 1e-3 {
			t.Errorf("much salt: %g A/m2 at place %d and %g in the middle", g, i, s.Give[0])
		}
	}
	d.Salt = 1e-6
	s = run(t, d, 600, 20)
	for i, g := range s.Give {
		if math.Abs(g/s.Take[i]-1) > 1e-3 {
			t.Errorf("no salt: place %d gives %g A/m2 and takes %g", i, g, s.Take[i])
		}
	}
}

// A finer grid and shorter steps give the same drop.
func TestFiner(t *testing.T) {
	d := standard()
	a := run(t, d, 21600, 120)
	d.Rings, d.Layers = 120, 24
	b := run(t, d, 21600, 160)
	p, _ := a.Border()
	q, _ := b.Border()
	t.Logf("current %.5g and %.5g A, iron gone from the inner half %.4f and %.4f, border %.4f and %.4f mm", a.Total(a.Take), b.Total(b.Take),
		a.Inside(a.Gone, 2e-3), b.Inside(b.Gone, 2e-3), 1000*p, 1000*q)
	if x := a.Total(a.Take) / b.Total(b.Take); math.Abs(x-1) > 0.01 {
		t.Errorf("the current changes by the factor %.4f", x)
	}
	if x := a.Inside(a.Gone, 2e-3) - b.Inside(b.Gone, 2e-3); math.Abs(x) > 0.01 {
		t.Errorf("the part from the inner half changes by %.4f", x)
	}
	if math.Abs(p-q) > 0.03e-3 {
		t.Errorf("the border moves from %g to %g m", p, q)
	}
}

func TestErrors(t *testing.T) {
	for _, f := range []func(*Drop){func(d *Drop) { d.Radius = 0 }, func(d *Drop) { d.Height = 5e-3 }, func(d *Drop) { d.Oxygen = 0 }, func(d *Drop) { d.D = math.Inf(1) },
		func(d *Drop) { d.Rate = math.NaN() }, func(d *Drop) { d.Salt = -1 }, func(d *Drop) { d.Film = 2 }, func(d *Drop) { d.Rings = 1 }, func(d *Drop) { d.Layers = 0 }} {
		d := standard()
		f(&d)
		if _, err := d.Start(); err == nil {
			t.Errorf("%+v: no error", d)
		}
	}
	if err := start(t, standard()).Step(0); err == nil {
		t.Error("a step of 0 s: no error")
	}
}
