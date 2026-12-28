package surface

import (
	"math"
	"testing"
)

// The places, heights and curvatures come from data/Q2/muller-brown, which a Python program computed.
func TestPlaces(t *testing.T) {
	for _, c := range []struct {
		name                       string
		x, y, height, small, large float64
	}{
		{"left valley", -0.5582, 1.4417, -146.700, 410.5, 4068.2},
		{"right valley", 0.6235, 0.0280, -108.167, 543.8, 3005.4},
		{"middle valley", -0.0500, 0.4667, -80.768, 221.0, 1479.2},
		{"high pass", -0.8220, 0.6243, -40.665, -750.9, 490.2},
		{"low pass", 0.2125, 0.2930, -72.249, -735.2, 510.9},
	} {
		p := Place{c.x, c.y}
		height, slope := At(p)
		if math.Abs(height-c.height) > 0.001 || slope.Long() > 0.5 {
			t.Errorf("%s: height %.4f, slope %.3f", c.name, height, slope.Long())
		}
		small, large := Main(p)
		if math.Abs(small-c.small) > 0.5 || math.Abs(large-c.large) > 0.5 {
			t.Errorf("%s: curvatures %.1f and %.1f", c.name, small, large)
		}
	}
}

// The slopes against differences of the height, and the curvatures against differences of the slopes.
func TestDifferences(t *testing.T) {
	const d = 1e-5
	for _, p := range []Place{{-1, 0.8}, {-0.75, 0.55}, {0, 1.5}, {0.5, 0.5}, {1, 1}} {
		_, slope := At(p)
		xx, xy, yy := Bend(p)
		right, a := At(Place{p.X + d, p.Y})
		left, b := At(Place{p.X - d, p.Y})
		up, e := At(Place{p.X, p.Y + d})
		down, f := At(Place{p.X, p.Y - d})
		for _, c := range [][2]float64{
			{(right - left) / 2 / d, slope.X}, {(up - down) / 2 / d, slope.Y},
			{(a.X - b.X) / 2 / d, xx}, {(a.Y - b.Y) / 2 / d, xy}, {(e.X - f.X) / 2 / d, xy}, {(e.Y - f.Y) / 2 / d, yy},
		} {
			if math.Abs(c[0]-c[1]) > 0.01 {
				t.Errorf("at %v: %.4f by differences, %.4f by the formula", p, c[0], c[1])
			}
		}
	}
}
