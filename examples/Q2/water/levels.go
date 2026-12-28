package water

import (
	"math"
	"sort"
)

// Levels solves F C = S C E: the levels from low to high, and the orbitals as columns.
func Levels(f, s Matrix) ([]float64, Matrix) {
	n := len(f)
	// The matrix 1/sqrt(S) makes functions that do not overlap
	size, u := turn(s)
	x := square(n)
	for a := range x {
		for b := range x {
			for i := range size {
				x[a][b] += u[a][i] * u[b][i] / math.Sqrt(size[i])
			}
		}
	}
	levels, c := turn(times(x, times(f, x)))
	return levels, times(x, c)
}

func times(a, b Matrix) Matrix {
	c := square(len(a))
	for i := range a {
		for j := range a {
			for k := range a {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// turn makes a symmetric matrix diagonal by turning two axes at a time (Jacobi 1846).
func turn(m Matrix) ([]float64, Matrix) {
	n := len(m)
	a, u := square(n), square(n)
	for i := range m {
		copy(a[i], m[i])
		u[i][i] = 1
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := 0; j < i; j++ {
				off += a[i][j] * a[i][j]
			}
		}
		if off < 1e-26 {
			break
		}
		for i := 0; i < n; i++ {
			for j := 0; j < i; j++ {
				if a[i][j] == 0 {
					continue
				}
				angle := math.Atan2(2*a[i][j], a[j][j]-a[i][i]) / 2
				c, s := math.Cos(angle), math.Sin(angle)
				for k := 0; k < n; k++ {
					a[i][k], a[j][k] = c*a[i][k]-s*a[j][k], s*a[i][k]+c*a[j][k]
				}
				for k := 0; k < n; k++ {
					a[k][i], a[k][j] = c*a[k][i]-s*a[k][j], s*a[k][i]+c*a[k][j]
					u[k][i], u[k][j] = c*u[k][i]-s*u[k][j], s*u[k][i]+c*u[k][j]
				}
			}
		}
	}
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(i, j int) bool { return a[order[i]][order[i]] < a[order[j]][order[j]] })
	values, vectors := make([]float64, n), square(n)
	for i, from := range order {
		values[i] = a[from][from]
		for k := 0; k < n; k++ {
			vectors[k][i] = u[k][from]
		}
	}
	return values, vectors
}
