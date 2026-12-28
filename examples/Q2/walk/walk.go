// Package walk goes downhill on the test surface by three rules: a fixed factor,
// a search along the line, and a curvature that is learned on the way.
package walk

import (
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/surface"
)

type place = surface.Place

// Small is the slope at which a walk stops.
const Small = 0.001

// region fixed
// Fixed goes downhill. Each step is the slope times a factor that never changes.
func Fixed(p place, factor float64, most int) (path []place, settled bool) {
	path = append(path, p)
	for len(path) <= most {
		_, slope := surface.At(p)
		if slope.Long() < Small {
			return path, true
		}
		p = p.Plus(slope.Times(-factor))
		path = append(path, p)
	}
	return path, false
}

// endregion

// shorter halves a step until the height falls by a small part
// of what the slope promises.
func shorter(p, step, slope place, height float64) place {
	for t := 0; t < 40; t++ {
		if h, _ := surface.At(p.Plus(step)); h <= height+1e-4*slope.Dot(step) {
			break
		}
		step = step.Times(0.5)
	}
	return step
}

// Search goes downhill along the slope. It begins with the factor 0.001
// and halves it until the height falls.
func Search(p place, most int) (path []place, settled bool) {
	path = append(path, p)
	for len(path) <= most {
		height, slope := surface.At(p)
		if slope.Long() < Small {
			return path, true
		}
		p = p.Plus(shorter(p, slope.Times(-0.001), slope, height))
		path = append(path, p)
	}
	return path, false
}

// region learned
// Learned goes downhill with a guess of the curvature, and mends the guess at each step.
func Learned(p place, most int) (path []place, settled bool) {
	path = append(path, p)
	guess := Guess{XX: 0.001, YY: 0.001}
	height, slope := surface.At(p)
	for len(path) <= most {
		if slope.Long() < Small {
			return path, true
		}
		step := guess.Of(slope).Times(-1)
		if step.Long() > 0.2 {
			step = step.Times(0.2 / step.Long())
		}
		step = shorter(p, step, slope, height)
		p = p.Plus(step)
		path = append(path, p)

		before := slope
		height, slope = surface.At(p)
		guess = guess.Learn(step, slope.Plus(before.Times(-1)))
	}
	return path, false
}

// endregion

// region guess
// Guess is one divided by the curvature, as a table of two rows. XY stands in it twice.
type Guess struct{ XX, XY, YY float64 }

// Of multiplies the table with a pair.
func (g Guess) Of(p place) place {
	return place{X: g.XX*p.X + g.XY*p.Y, Y: g.XY*p.X + g.YY*p.Y}
}

// Learn mends the guess, so that the last step belongs to the last change of the slope.
func (g Guess) Learn(step, change place) Guess {
	fall := change.Dot(step)
	if fall <= 1e-12 {
		return g
	}
	w := g.Of(change)
	k := (1 + change.Dot(w)/fall) / fall
	return Guess{
		XX: g.XX + k*step.X*step.X - 2*w.X*step.X/fall,
		XY: g.XY + k*step.X*step.Y - (w.X*step.Y+w.Y*step.X)/fall,
		YY: g.YY + k*step.Y*step.Y - 2*w.Y*step.Y/fall,
	}
}

// endregion

// Valley names the valley that is nearest to a place.
func Valley(p place) string {
	best, name := math.Inf(1), ""
	for _, v := range []struct {
		name string
		at   place
	}{
		{"left", place{X: -0.5582, Y: 1.4417}},
		{"middle", place{X: -0.05, Y: 0.4667}},
		{"right", place{X: 0.6235, Y: 0.028}},
	} {
		if far := p.Plus(v.at.Times(-1)).Long(); far < best {
			best, name = far, v.name
		}
	}
	return name
}
