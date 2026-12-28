package pass

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/surface"
	"github.com/tamnd/chemistry3-handbook/examples/Q2/walk"
)

func near(p place, x, y, far float64) bool { return math.Hypot(p.X-x, p.Y-y) < far }

// The two directions are one long, stand at a right angle, and do not mix.
func TestSplit(t *testing.T) {
	for _, p := range []place{{X: -1, Y: 0.8}, {X: -0.822, Y: 0.6243}, {X: 0.5, Y: 0.5}, {X: -0.5582, Y: 1.4417}} {
		soft, stiff := Split(p)
		xx, xy, yy := surface.Bend(p)
		turn := func(q place) place { return place{X: xx*q.X + xy*q.Y, Y: xy*q.X + yy*q.Y} }
		low, high := surface.Main(p)
		for _, c := range [][2]float64{
			{soft.Long(), 1}, {stiff.Long(), 1}, {soft.Dot(stiff), 0},
			{soft.Dot(turn(soft)), low}, {stiff.Dot(turn(stiff)), high}, {soft.Dot(turn(stiff)), 0},
		} {
			if math.Abs(c[0]-c[1]) > 1e-8 {
				t.Errorf("at %v: %.9f, not %.9f", p, c[0], c[1])
			}
		}
	}
}

// Starts that arrive, and starts that do not. The numbers of steps are those of a Python program for the same rule.
func TestClimb(t *testing.T) {
	for _, c := range []struct {
		from    place
		steps   int
		settled bool
		x, y    float64
	}{
		{place{X: -1, Y: 0.8}, 6, true, -0.8220, 0.6243},
		{place{X: -0.7, Y: 1.2}, 13, true, -0.8220, 0.6243},
		{place{X: 0.5, Y: 0}, 11, true, 0.2125, 0.2930},
		{place{X: 0.05, Y: 0.4}, 5, true, 0.2125, 0.2930},
		{place{X: -0.5, Y: 1.5}, 200, false, 0, 0},
	} {
		path, settled := Climb(c.from, 0.1, 200)
		end := path[len(path)-1]
		if settled != c.settled || len(path)-1 != c.steps || settled && !near(end, c.x, c.y, 1e-3) {
			t.Errorf("from %v: %d steps, settled %v, end %v", c.from, len(path)-1, settled, end)
		}
		if low, high := surface.Main(end); settled && !(low < 0 && high > 0) {
			t.Errorf("from %v: curvatures %.1f and %.1f are not those of a pass", c.from, low, high)
		}
	}
}

func TestDown(t *testing.T) {
	for _, c := range []struct {
		top  place
		ends map[string]bool
	}{
		{place{X: -0.8220, Y: 0.6243}, map[string]bool{"left": true, "middle": true}},
		{place{X: 0.2125, Y: 0.2930}, map[string]bool{"middle": true, "right": true}},
	} {
		for _, side := range []float64{1, -1} {
			path := Down(c.top, side, 0.01)
			end := path[len(path)-1]
			name := walk.Valley(end)
			if !c.ends[name] {
				t.Errorf("from %v on side %v: a second end in the %s valley", c.top, side, name)
			}
			delete(c.ends, name)
			// a walk downhill from the end stays in the same valley and hardly moves
			rest, _ := walk.Fixed(end, 0.0002, 1000)
			if far := rest[len(rest)-1].Plus(end.Times(-1)).Long(); far > 0.05 {
				t.Errorf("from %v on side %v: the way stops %.3f before the bottom", c.top, side, far)
			}
		}
	}
}
