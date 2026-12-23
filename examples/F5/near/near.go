// Package near compares two numbers that were computed.
package near

import "math"

// region near
// Near says if got is as close to want as the share of want allows.
func Near(got, want, share float64) bool {
	return math.Abs(got-want) <= share*math.Abs(want)
}

// endregion
