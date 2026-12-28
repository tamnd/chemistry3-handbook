// Package pass looks for a pass of the test surface, and goes down from it on both sides.
package pass

import (
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/surface"
)

type place = surface.Place

// Small is the slope at which a walk uphill stops.
const Small = 0.001

// region split
// Split gives two directions at a place: along the first the land bends
// least, and the second is at a right angle to it.
func Split(p place) (soft, stiff place) {
	xx, xy, yy := surface.Bend(p)
	turn := math.Atan2(2*xy, xx-yy) / 2
	return place{X: -math.Sin(turn), Y: math.Cos(turn)},
		place{X: math.Cos(turn), Y: math.Sin(turn)}
}

// endregion

// region step
// Step goes up along the soft direction and down along the stiff one,
// and never farther than the radius of trust.
func Step(p place, radius float64) place {
	_, slope := surface.At(p)
	soft, stiff := Split(p)
	low, high := surface.Main(p)
	up := slope.Dot(soft) / math.Abs(low)
	down := -slope.Dot(stiff) / math.Abs(high)
	step := soft.Times(up).Plus(stiff.Times(down))
	if step.Long() > radius {
		step = step.Times(radius / step.Long())
	}
	return step
}

// endregion

// Climb takes steps until the land is flat, or until it has taken the last one allowed.
func Climb(p place, radius float64, most int) (path []place, settled bool) {
	path = append(path, p)
	for len(path) <= most {
		if _, slope := surface.At(p); slope.Long() < Small {
			return path, true
		}
		p = p.Plus(Step(p, radius))
		path = append(path, p)
	}
	return path, false
}

// region down
// Down follows the steepest way from a pass, in pieces of the same length.
// The side is +1 or -1. It stops when the height does not fall any more.
func Down(top place, side, piece float64) (path []place) {
	soft, _ := Split(top)
	p := top.Plus(soft.Times(side * piece))
	path = []place{top, p}
	for {
		height, slope := surface.At(p)
		half := p.Plus(slope.Times(-piece / 2 / slope.Long()))
		_, slope = surface.At(half)
		next := p.Plus(slope.Times(-piece / slope.Long()))
		if h, _ := surface.At(next); h >= height {
			return path
		}
		p = next
		path = append(path, p)
	}
}

// endregion
