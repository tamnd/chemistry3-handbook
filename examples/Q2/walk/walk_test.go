package walk

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/surface"
)

// The numbers of steps and the ends come from data/Q2/muller-brown, which a Python program computed.
func TestThreeRules(t *testing.T) {
	for _, c := range []struct {
		start                  place
		fixed, search, learned int
		ends                   [3]string
	}{
		{place{X: -1, Y: 0.8}, 160, 53, 9, [3]string{"deep", "deep", "deep"}},
		{place{X: -0.75, Y: 0.55}, 278, 51, 10, [3]string{"middle", "middle", "middle"}},
		{place{X: 0, Y: 1.5}, 141, 86, 7, [3]string{"deep", "deep", "deep"}},
		{place{X: 0.5, Y: 0.5}, 271, 39, 15, [3]string{"middle", "right", "right"}},
		{place{X: 1, Y: 1}, 268, 47, 14, [3]string{"middle", "middle", "right"}},
	} {
		a, one := Fixed(c.start, 0.0002, 1000)
		b, two := Search(c.start, 1000)
		d, three := Learned(c.start, 1000)
		if !one || !two || !three {
			t.Errorf("from %v a walk did not settle", c.start)
		}
		for i, w := range [][]place{a, b, d} {
			if n, want := len(w)-1, []int{c.fixed, c.search, c.learned}[i]; n != want {
				t.Errorf("from %v, rule %d: %d steps, want %d", c.start, i+1, n, want)
			}
			if end := Valley(w[len(w)-1]); end != c.ends[i] {
				t.Errorf("from %v, rule %d: ends in %s, want %s", c.start, i+1, end, c.ends[i])
			}
		}
	}
}

func TestFactors(t *testing.T) {
	for _, c := range []struct {
		factor float64
		steps  int
	}{{0.0001, 319}, {0.0002, 157}, {0.0003, 103}, {0.0004, 76}, {0.00045, 67}, {0.0005, -1}, {0.0006, -1}, {0.0008, -1}} {
		path, settled := Fixed(place{X: -0.75, Y: 0.8}, c.factor, 1000)
		if settled != (c.steps > 0) || settled && len(path)-1 != c.steps {
			t.Errorf("factor %g: %d steps, settled %v, want %d", c.factor, len(path)-1, settled, c.steps)
		}
	}
}

// After learning, the guess gives the last step for the last change of the slope.
func TestLearn(t *testing.T) {
	step, change := place{X: 0.02, Y: -0.03}, place{X: 11, Y: -40}
	got := Guess{XX: 0.001, YY: 0.001}.Learn(step, change).Of(change)
	if math.Abs(got.X-step.X) > 1e-12 || math.Abs(got.Y-step.Y) > 1e-12 {
		t.Errorf("the mended guess gives %v and not %v", got, step)
	}
}

// On a downhill walk with a search no height is above the one before.
func TestNeverUp(t *testing.T) {
	path, _ := Search(place{X: 0.5, Y: 0.5}, 1000)
	for i := 1; i < len(path); i++ {
		before, _ := surface.At(path[i-1])
		if now, _ := surface.At(path[i]); now > before {
			t.Errorf("step %d goes up from %.4f to %.4f", i, before, now)
		}
	}
}
