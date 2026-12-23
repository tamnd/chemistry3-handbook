package network

import "math"

// region rates
// Rates gives the rate of each step for the concentrations c.
func (n Network) Rates(c []float64) []float64 {
	rates := make([]float64, len(n.K))
	for j, k := range n.K {
		rates[j] = k
		for _, i := range n.Left[j] {
			rates[j] = rates[j] * c[i]
		}
	}
	return rates
}

// endregion

// region slopes
// Slopes gives how fast each concentration changes.
func (n Network) Slopes(c []float64) []float64 {
	slopes := make([]float64, len(c))
	for j, rate := range n.Rates(c) {
		for i, change := range n.Change[j] {
			slopes[i] = slopes[i] + change*rate
		}
	}
	return slopes
}

// endregion

// region light
// Light gives the same list for a sun that stands high (1, overhead) or low (near 0).
// At 0 and below the horizon no step gets light.
func (n Network) Light(high float64) Network {
	k := make([]float64, len(n.K))
	copy(k, n.K)
	for j, s := range n.Sun {
		if len(s) == 3 && high > 0 {
			k[j] = s[0] * math.Pow(high, s[1]) * math.Exp(-s[2]/high)
		}
	}
	n.K = k
	return n
}

// endregion

// Bends gives a table: Bends(c)[i][m] says how much slope i changes when a little of substance m is added,
// for each unit of it. The step that looks from its end needs this table.
func (n Network) Bends(c []float64) [][]float64 {
	table := make([][]float64, len(c))
	for i := range table {
		table[i] = make([]float64, len(c))
	}
	for j, k := range n.K {
		for p, m := range n.Left[j] {
			part := k // the rate without particle p
			for q, i := range n.Left[j] {
				if q != p {
					part *= c[i]
				}
			}
			for i, change := range n.Change[j] {
				table[i][m] += change * part
			}
		}
	}
	return table
}

// Faster gives the same list, with the constant of step j multiplied by the number times.
func (n Network) Faster(j int, times float64) Network {
	k := append([]float64{}, n.K...)
	sun := append([][]float64{}, n.Sun...)
	k[j] = k[j] * times
	if len(sun[j]) == 3 {
		sun[j] = []float64{sun[j][0] * times, sun[j][1], sun[j][2]}
	}
	n.K, n.Sun = k, sun
	return n
}
