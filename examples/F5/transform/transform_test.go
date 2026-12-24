package transform

import (
	"math"
	"math/cmplx"
	"os"
	"strings"
	"testing"
)

func near(got, want, by float64) bool { return math.Abs(got-want) <= by }

// The numbers were worked out by hand in Section 7.1 and with numpy.fft.fft.
func TestForward(t *testing.T) {
	h := math.Sqrt2 / 4
	cases := []struct {
		name string
		y    []float64
		want []float64
	}{
		{"one wave and three waves", []float64{1.5, h, 0, -h, -1.5, -h, 0, h}, []float64{0, 4, 0, 2, 0, 2, 0, 4}},
		{"all the same", []float64{2, 2, 2, 2}, []float64{8, 0, 0, 0}},
		{"one spike", []float64{1, 0, 0, 0}, []float64{1, 1, 1, 1}},
		{"up and down", []float64{1, -1, 1, -1}, []float64{0, 0, 4, 0}},
		{"four numbers", []float64{3, 1, -1, 1}, []float64{4, 4, 0, 4}},
		{"one reading", []float64{5}, []float64{5}},
		{"none", nil, nil},
	}
	for _, c := range cases {
		got := Forward(Numbers(c.y))
		if len(got) != len(c.want) {
			t.Fatalf("%s: %d numbers, want %d", c.name, len(got), len(c.want))
		}
		for j := range got {
			if cmplx.Abs(got[j]-complex(c.want[j], 0)) > 1e-12 {
				t.Errorf("%s: number %d is %v, want %g", c.name, j, got[j], c.want[j])
			}
		}
	}
	// A wave that begins a quarter of a turn later: a sine has -i times half the readings, and +i in the mirror.
	got := Forward([]complex128{0, 1, 0, -1})
	for j, want := range []complex128{0, -2i, 0, 2i} {
		if cmplx.Abs(got[j]-want) > 1e-12 {
			t.Errorf("sine: number %d is %v, want %v", j, got[j], want)
		}
	}
}

// Whatever the readings are, Back gives them again.
func TestThereAndBack(t *testing.T) {
	for _, all := range []int{1, 2, 3, 7, 8, 100} {
		y := []complex128{}
		for n := range all {
			y = append(y, complex(math.Sin(float64(n*n)), math.Cos(3*float64(n))))
		}
		for n, reading := range Back(Forward(y)) {
			if cmplx.Abs(reading-y[n]) > 1e-10 {
				t.Errorf("%d readings: reading %d came back as %v, want %v", all, n, reading, y[n])
			}
		}
	}
}

// For plain readings the number for all-j is the mirror of the number for j.
func TestMirror(t *testing.T) {
	numbers := Forward(Numbers([]float64{3, -1, 4, 1, -5, 9, 2}))
	for j := 1; j < len(numbers); j++ {
		if cmplx.Abs(numbers[j]-cmplx.Conj(numbers[len(numbers)-j])) > 1e-12 {
			t.Errorf("number %d is no mirror", j)
		}
	}
}

func TestHann(t *testing.T) {
	for n, want := range []float64{0, 0.5, 1, 0.5} {
		if got := Hann([]float64{1, 1, 1, 1})[n]; !near(got, want, 1e-15) {
			t.Errorf("weight %d is %g, want %g", n, got, want)
		}
	}
}

// The weights are those of the page: a single 1 among zeros brings them out.
func TestWeights(t *testing.T) {
	one := []float64{0, 0, 0, 0, 1, 0, 0, 0, 0}
	for i, want := range []float64{-3, 12, 17, 12, -3} {
		if got := Parabola(one, 2)[i] * 35; !near(got, want, 1e-12) {
			t.Errorf("parabola: weight %d is %g/35, want %g/35", i, got, want)
		}
		if got := Mean(one, 2)[i]; !near(got, 0.2, 1e-15) {
			t.Errorf("mean: weight %d is %g, want 0.2", i, got)
		}
	}
}

// A mean leaves a straight line as it is, a parabola leaves a parabola as it is, and too few readings give nothing.
func TestWhatStays(t *testing.T) {
	line, square := []float64{}, []float64{}
	for i := range 30 {
		x := float64(i)
		line = append(line, 2*x-7)
		square = append(square, 0.5*x*x-3*x+1)
	}
	for m := range 8 {
		for i, got := range Mean(line, m) {
			if !near(got, line[i+m], 1e-10) {
				t.Errorf("mean, m = %d: %g, want %g", m, got, line[i+m])
			}
		}
		for i, got := range Parabola(square, m) {
			if !near(got, square[i+m], 1e-10) {
				t.Errorf("parabola, m = %d: %g, want %g", m, got, square[i+m])
			}
		}
	}
	if len(Mean(line[:4], 2)) != 0 || len(Parabola(line[:4], 2)) != 0 {
		t.Error("four readings gave a mean of five")
	}
}

func TestRead(t *testing.T) {
	step, readings, err := Read(strings.NewReader("# computed\npath_um,reading\n-5.0,1\n-2.5, 2\n\n0.0,3\n"))
	if err != nil || len(readings) != 3 || readings[2] != 3 || !near(step, 2.5e-4, 1e-15) {
		t.Errorf("got step %g, readings %v, error %v", step, readings, err)
	}
	bad := []struct{ text, want string }{
		{"0,1\n1;2\n", `line 2: found 1 numbers in "1;2", and expected 2, the path difference and the reading`},
		{"0,1\n1,2O\n", `line 2, column 2: found "2O", and expected a number`},
		{"0,1\n1,NaN\n", `line 2, column 2: found "NaN", and expected a number`},
		{"0,1\n0,2\n", "line 2: the path difference 0 does not come after 0; is the file sorted?"},
		{"0,1\n1,2\n2,3\n4,4\n", "line 4: found the path difference 4, and expected 3.0000, because all steps must be equal"},
		{"# computed\n0,1\n", "the file has 1 readings, and a spectrum needs at least 2"},
	}
	for _, c := range bad {
		if _, _, err := Read(strings.NewReader(c.text)); err == nil || err.Error() != c.want {
			t.Errorf("%q: got %v, want %s", c.text, err, c.want)
		}
	}
}

// The record of the lab. The step is four waves of the red light with 632.8 nm.
func TestLabRecord(t *testing.T) {
	file, err := os.Open("../data/07-three-lines.csv")
	if err != nil {
		t.Fatal(err)
	}
	defer file.Close()
	step, readings, err := Read(file)
	if err != nil || len(readings) != 1024 || !near(step, 4*632.8e-7, 1e-9) {
		t.Errorf("got %d readings, step %g, error %v", len(readings), step, err)
	}
}
