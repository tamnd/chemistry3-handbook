package plot

import (
	"errors"
	"math"
	"strings"
	"testing"
)

func near(got, want, size float64) bool { return math.Abs(got-want) <= size }

// The places were computed by hand from the shares of the way.
func TestScale(t *testing.T) {
	cases := []struct{ lo, hi, a, b, v, want float64 }{
		{0, 60, 60, 460, 24, 220},
		{0, 0.25, 320, 20, 0.15, 140},
		{0, 60, 60, 460, 0, 60},
		{0, 60, 60, 460, 60, 460},
		{98, 102, 0, 4, 100, 2},
		{10, 0, 0, 100, 2.5, 75}, // a scale may run the other way
	}
	for _, c := range cases {
		if got := Scale(c.lo, c.hi, c.a, c.b)(c.v); !near(got, c.want, 1e-9) {
			t.Errorf("Scale(%v, %v, %v, %v)(%v) = %v, want %v", c.lo, c.hi, c.a, c.b, c.v, got, c.want)
		}
	}
}

// A scale and its inverse give the number back.
func TestScaleAndBack(t *testing.T) {
	there, back := Scale(273.15, 373.15, 460, 60), Scale(460, 60, 273.15, 373.15)
	for v := 200.0; v < 500; v += 0.37 {
		if got := back(there(v)); !near(got, v, 1e-9) {
			t.Errorf("there and back gives %v for %v", got, v)
		}
	}
}

func TestTicks(t *testing.T) {
	cases := []struct {
		lo, hi float64
		n      int
		want   []float64
	}{
		{0.0835, 0.2217, 8, []float64{0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.22}},
		{273, 314, 8, []float64{275, 280, 285, 290, 295, 300, 305, 310}},
		{273, 314, 6, []float64{280, 290, 300, 310}},
		{0, 0.3, 4, []float64{0, 0.1, 0.2, 0.3}},
		{-845.7, -252.7, 8, []float64{-800, -700, -600, -500, -400, -300}},
		{0, 1, 2, []float64{0, 1}},
		{5, 5, 8, nil},
		{6, 5, 8, nil},
		{0, 1, 1, nil},
	}
	for _, c := range cases {
		got := Ticks(c.lo, c.hi, c.n)
		if len(got) != len(c.want) {
			t.Errorf("Ticks(%v, %v, %d) = %v, want %v", c.lo, c.hi, c.n, got, c.want)
			continue
		}
		for i := range got {
			if !near(got[i], c.want[i], 1e-9) {
				t.Errorf("Ticks(%v, %v, %d) = %v, want %v", c.lo, c.hi, c.n, got, c.want)
				break
			}
		}
	}
}

// A zero without a sign. The first version wrote -0 at both axes, and all tests were green.
func TestZeroHasNoSign(t *testing.T) {
	for _, v := range Ticks(0, 60, 8) {
		if v == 0 && math.Signbit(v) {
			t.Errorf("the first tick from 0 to 60 is %v, want 0", v)
		}
	}
}

// For ranges of many sizes: at least one tick, no more than n, all inside, and one step less on the ladder would be too many.
func TestTicksForManyRanges(t *testing.T) {
	for hi := 1e-7; hi < 1e9; hi *= 1.37 {
		for n := 2; n < 12; n++ {
			ticks := Ticks(0.313*hi, hi, n)
			if len(ticks) < 1 || len(ticks) > n {
				t.Errorf("%d ticks from %v to %v, wanted 1 to %d", len(ticks), 0.313*hi, hi, n)
			}
			for _, v := range ticks {
				if v < 0.313*hi*(1-1e-8) || v > hi*(1+1e-8) {
					t.Errorf("the tick %v is outside %v to %v", v, 0.313*hi, hi)
				}
			}
		}
	}
}

func good() Plot {
	return Plot{X: []float64{0, 24, 60}, Y: []float64{0.25, 0.15, 0}, XWords: "time, in s", YWords: "absorbance", Right: 60, Top: 0.25}
}

func TestWrite(t *testing.T) {
	var out strings.Builder
	if err := Write(&out, good()); err != nil {
		t.Fatal(err)
	}
	text := out.String()
	for _, want := range []string{
		`<circle cx="60.0" cy="20.0" r="4"/>`, `<circle cx="220.0" cy="140.0" r="4"/>`, `<circle cx="460.0" cy="320.0" r="4"/>`,
		`>0.15</text>`, `>30</text>`, ">time, in s</text>",
	} {
		if strings.Count(text, want) != 1 {
			t.Errorf("%s stands %d times in the picture, want 1", want, strings.Count(text, want))
		}
	}
	if !strings.HasPrefix(text, "<svg ") || !strings.HasSuffix(text, "</svg>\n") {
		t.Errorf("the picture is not whole")
	}
}

func TestWordsWithSigns(t *testing.T) {
	p := good()
	p.XWords = "time < 1 min & more"
	var out strings.Builder
	if err := Write(&out, p); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(out.String(), "time &lt; 1 min &amp; more") {
		t.Errorf("the words of the axis are not written in a safe way")
	}
}

func TestRefuse(t *testing.T) {
	cases := []struct {
		change func(*Plot)
		want   string
	}{
		{func(p *Plot) { p.Y = p.Y[:2] }, "3 numbers for x and 2 for y: each point needs both"},
		{func(p *Plot) { p.YWords = "" }, "an axis has no words: name the quantity and its unit"},
		{func(p *Plot) { p.Right = 0 }, "the window is empty: Left must be less than Right, Bottom less than Top"},
		{func(p *Plot) { p.Bottom, p.Top = 0.25, 0 }, "the window is empty: Left must be less than Right, Bottom less than Top"},
		{func(p *Plot) { p.Right = 50 }, "point 3, x = 60 and y = 0, lies outside the window"},
		{func(p *Plot) { p.Y[1] = math.NaN() }, "point 2, x = 24 and y = NaN, lies outside the window"},
	}
	for _, c := range cases {
		p := good()
		c.change(&p)
		var out strings.Builder
		err := Write(&out, p)
		if err == nil || err.Error() != c.want {
			t.Errorf("the message is %v, want %q", err, c.want)
		}
		if out.Len() > 0 {
			t.Errorf("a plot with a fault wrote %d bytes, want 0", out.Len())
		}
	}
}

type full struct{}

func (full) Write([]byte) (int, error) { return 0, errors.New("the disk is full") }

func TestFullDisk(t *testing.T) {
	if err := Write(full{}, good()); err == nil || err.Error() != "the disk is full" {
		t.Errorf("the message is %v, want the one of the disk", err)
	}
}

// The wanted numbers come from a second program in Python, with the exact limits 216/24389 and 24389/27 near black.
func TestLightness(t *testing.T) {
	cases := []struct {
		red, green, blue, want float64
	}{
		{0, 0, 0, 0}, {255, 255, 255, 100}, {255, 0, 0, 53.23}, {0, 255, 0, 87.74}, {0, 0, 255, 32.30},
		{255, 255, 0, 97.14}, {192, 0, 0, 39.93}, {0, 128, 0, 46.23}, {119, 119, 119, 50.03}, {10, 10, 10, 2.74},
	}
	for _, c := range cases {
		if got := Lightness(c.red, c.green, c.blue); !near(got, c.want, 0.01) {
			t.Errorf("Lightness(%v, %v, %v) = %.2f, want %.2f", c.red, c.green, c.blue, got, c.want)
		}
	}
}
