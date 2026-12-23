package network

import (
	"fmt"
	"math"
)

// region tolerance
// A Tolerance says which error of one step we accept: a share of the amount,
// plus the floor.
type Tolerance struct {
	Share float64 // 1e-4 is one part in ten thousand
	Floor float64 // what may be wrong even where the amount is zero
}

// endregion

// Work counts what a run did, and it remembers the length for the next step.
type Work struct {
	Steps, Refused int
	Next           float64 // seconds
}

// Follow gives the concentrations at each of the times. The program chooses its steps itself.
func Follow(n Network, c0, times []float64, tol Tolerance) ([][]float64, Work, error) {
	if len(c0) != len(n.Names) {
		return nil, Work{}, fmt.Errorf("found %d concentrations for %d substances", len(c0), len(n.Names))
	}
	if !(tol.Share > 0 && tol.Floor > 0) {
		return nil, Work{}, fmt.Errorf("found the tolerance %g with the floor %g; wanted two numbers above zero", tol.Share, tol.Floor)
	}
	for i, v := range c0 {
		if !(v >= 0 && v < 1e300) {
			return nil, Work{}, fmt.Errorf("found %g for %s; wanted an amount that is not negative", v, n.Names[i])
		}
	}
	work := Work{}
	c, now := c0, 0.0
	var answers [][]float64
	for _, until := range times {
		if !(until >= now) {
			return nil, Work{}, fmt.Errorf("found the time %g after %g; wanted times that grow", until, now)
		}
		var err error
		c, err = n.Go(c, until-now, tol, &work)
		if err != nil {
			return nil, Work{}, fmt.Errorf("after %g s: %w", now, err)
		}
		now = until
		answers = append(answers, c)
	}
	return answers, work, nil
}

// Go goes on from c for so many seconds. It begins with the length work.Next, or with a very short step.
func (n Network) Go(c []float64, seconds float64, tol Tolerance, work *Work) ([]float64, error) {
	h := work.Next
	if h == 0 {
		h = 1e-9 * seconds
	}
	for now := 0.0; now < seconds; {
		last := now+h >= seconds
		if last {
			work.Next, h = h, seconds-now
		}
		// region control
		best, miss := n.twoHalves(c, h, tol) // miss: the error, in units of the tolerance
		if miss <= 1 {
			c, now = best, now+h
			work.Steps++
		} else {
			work.Refused++ // we go back to c
		}
		h = h * min(5, max(0.2, 0.9/math.Sqrt(miss)))
		// endregion
		if last && miss <= 1 {
			work.Next = max(work.Next, h)
			return c, nil
		}
		if h < 1e-15*seconds {
			return nil, fmt.Errorf("the step has become too short, %.1g s, and the error is still too large", h)
		}
	}
	return c, nil
}

// region halves
// twoHalves goes once with h and twice with h/2. The difference shows the error,
// and the better answer takes it away.
func (n Network) twoHalves(c []float64, h float64, tol Tolerance) ([]float64, float64) {
	one, err1 := n.End(c, h)
	half, err2 := n.End(c, h/2)
	if err1 != nil || err2 != nil {
		return nil, 100 // no answer: as good as a large error
	}
	two, err := n.End(half, h/2)
	if err != nil {
		return nil, 100
	}
	miss := 1e-6
	best := make([]float64, len(c))
	for i := range c {
		best[i] = two[i] + (two[i] - one[i])
		allowed := tol.Share*math.Abs(two[i]) + tol.Floor
		miss = max(miss, math.Abs(two[i]-one[i])/allowed)
	}
	return best, miss
}

// endregion
