package transform

// region mean
// Mean puts the mean of a reading and its m neighbours on each side in
// the place of the reading. The first m and the last m readings fall away.
func Mean(readings []float64, m int) []float64 {
	smooth := []float64{}
	for i := m; i < len(readings)-m; i++ {
		sum := 0.0
		for k := -m; k <= m; k++ {
			sum += readings[i+k]
		}
		smooth = append(smooth, sum/float64(2*m+1))
	}
	return smooth
}

// endregion

// Parabola lays a parabola through a reading and its m neighbours on each side, and puts the height of the parabola in
// the middle in the place of the reading. For m = 2 the weights are -3, 12, 17, 12, -3, each over 35. The first m and
// the last m readings fall away.
func Parabola(readings []float64, m int) []float64 {
	smooth := []float64{}
	for i := m; i < len(readings)-m; i++ {
		sum := 0.0
		for k := -m; k <= m; k++ {
			sum += float64(3*(3*m*m+3*m-1)-15*k*k) * readings[i+k]
		}
		smooth = append(smooth, sum/float64((2*m-1)*(2*m+1)*(2*m+3)))
	}
	return smooth
}
