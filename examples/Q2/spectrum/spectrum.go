// Package spectrum makes a curve from computed lines, finds the factor that moves
// computed waves onto measured bands, and says how much two curves are alike.
package spectrum

import "math"

// region curve

// Line is one computed motion: its wavenumber in 1/cm and its strength in km/mol.
type Line struct{ Wave, Strength float64 }

// Curve gives the molar absorption in L/(mol cm) at the places at. Each line gets the
// same shape, with the full width at half height in 1/cm. You choose the width.
func Curve(lines []Line, factor, width float64, at []float64) []float64 {
	y := make([]float64, len(at))
	for i, v := range at {
		for _, l := range lines {
			d := (v - factor*l.Wave) / (width / 2)
			top := 100 / math.Ln10 * l.Strength / (math.Pi * width / 2)
			y[i] += top / (1 + d*d)
		}
	}
	return y
}

// endregion

// region factor

// BestFactor gives the factor f with the smallest sum of squares of band - f*computed.
func BestFactor(bands, computed []float64) float64 {
	var above, below float64
	for i, w := range computed {
		above += bands[i] * w
		below += w * w
	}
	return above / below
}

// endregion

// Spread gives the typical misfit that is left after the factor f, in 1/cm. One
// number of the list is used up by the factor.
func Spread(bands, computed []float64, f float64) float64 {
	var sum float64
	for i, w := range computed {
		sum += (bands[i] - f*w) * (bands[i] - f*w)
	}
	return math.Sqrt(sum / float64(len(bands)-1))
}

// region likeness

// Likeness is 1 for two curves of the same shape and 0 for two that never overlap.
// The heights do not matter, because each curve is divided by its own size.
func Likeness(a, b []float64) float64 {
	var ab, aa, bb float64
	for i := range a {
		ab += a[i] * b[i]
		aa += a[i] * a[i]
		bb += b[i] * b[i]
	}
	return ab / math.Sqrt(aa*bb)
}

// endregion

// Straight is the straight line shift = A - B*sigma through known molecules.
type Straight struct{ A, B float64 }

// Through gives the line of least squares through the pairs of shielding and shift.
func Through(sigma, shift []float64) Straight {
	n := float64(len(sigma))
	var ms, md, sd, ss float64
	for i := range sigma {
		ms += sigma[i] / n
		md += shift[i] / n
	}
	for i := range sigma {
		sd += (sigma[i] - ms) * (shift[i] - md)
		ss += (sigma[i] - ms) * (sigma[i] - ms)
	}
	b := -sd / ss
	return Straight{A: md + b*ms, B: b}
}

// Shift gives the shift that belongs to a shielding.
func (l Straight) Shift(sigma float64) float64 { return l.A - l.B*sigma }
