package main

import blood "github.com/tamnd/chemistry3-handbook/sims/P2/blood/model"

// bloodState gives the closed bottle (which 0) or the open blood (which 1) after the acid: pH, HCO3-, CO2, H3O+, the
// capacity and the CO2 that has left.
func bloodState(base, kpa, acid float64, which int) ([]float64, error) {
	b := blood.Blood{Base: base, Pressure: kpa}
	f := b.Closed
	if which == 1 {
		f = b.Open
	} else if which != 0 {
		return nil, errArgs
	}
	s, err := f(acid)
	if err != nil {
		return nil, err
	}
	return []float64{s.PH, s.HCO3, s.CO2, s.H, s.Capacity, s.Gone}, nil
}

// bloodCurve gives the pH of the closed bottle and of the open blood for each of count amounts of acid from 0 to end.
func bloodCurve(base, kpa, end float64, count int) ([]float64, error) {
	xs, err := times(end, count)
	if err != nil {
		return nil, err
	}
	b := blood.Blood{Base: base, Pressure: kpa}
	out := make([]float64, 0, 2*count)
	for _, x := range xs {
		c, err := b.Closed(x)
		if err != nil {
			return nil, err
		}
		o, err := b.Open(x)
		if err != nil {
			return nil, err
		}
		out = append(out, c.PH, o.PH)
	}
	return out, nil
}
