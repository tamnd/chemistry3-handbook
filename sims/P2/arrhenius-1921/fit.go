package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"slices"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// gas is the molar gas constant in J/(mol K).
const gas = 8.314462618

// readTable reads the named columns of a CSV file whose comment lines start with #.
func readTable(path string, columns ...string) ([][]float64, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	var at []int
	var rows [][]float64
	s := bufio.NewScanner(f)
	for s.Scan() {
		if s.Text() == "" || strings.HasPrefix(s.Text(), "#") {
			continue
		}
		cells := strings.Split(s.Text(), ",")
		if at == nil {
			for _, c := range columns {
				i := slices.Index(cells, c)
				if i < 0 {
					return nil, fmt.Errorf("%s has no column %s", path, c)
				}
				at = append(at, i)
			}
			continue
		}
		row := make([]float64, len(at))
		for j, i := range at {
			if i >= len(cells) {
				return nil, fmt.Errorf("%s: a short line: %s", path, s.Text())
			}
			if row[j], err = strconv.ParseFloat(cells[i], 64); err != nil {
				return nil, fmt.Errorf("%s: %w", path, err)
			}
		}
		rows = append(rows, row)
	}
	if len(rows) == 0 && s.Err() == nil {
		return nil, fmt.Errorf("%s has no rows", path)
	}
	return rows, s.Err()
}

// readRun gives the times in min, the pressure of N2O5 that is left and the one of the start, in mmHg. The last line of
// the file, at the time inf, has the N2O5 of the start as the part that has reacted.
func readRun(path string) (t, left []float64, start float64, err error) {
	rows, err := readTable(path, "t_min", "p_mmHg")
	if err != nil {
		return nil, nil, 0, err
	}
	end := rows[len(rows)-1]
	if !math.IsInf(end[0], 1) {
		return nil, nil, 0, fmt.Errorf("%s has no last line at the time inf", path)
	}
	for _, r := range rows[:len(rows)-1] {
		t = append(t, r[0])
		left = append(left, end[1]-r[1])
	}
	return t, left, end[1], nil
}

// orders is what one run says about the order.
type orders struct {
	ln, inv stat.Line // ln c and 1/c against t
	// The part of the spread of ln c and of 1/c that the line misses: the sum of the squares of the residuals over the
	// sum of the squares about the mean.
	missLn, missInv float64
	order           stat.Line // ln of the rate against ln c, from the differences of neighbours; the slope is the order
}

func compare(t, c []float64) (o orders, err error) {
	n := len(c)
	ln, inv := make([]float64, n), make([]float64, n)
	var sl, si stat.Sample
	for i, x := range c {
		if !(x > 0) {
			return o, fmt.Errorf("nothing is left at %g min", t[i])
		}
		ln[i], inv[i] = math.Log(x), 1/x
		sl.Add(ln[i])
		si.Add(inv[i])
	}
	if o.ln, err = stat.Fit(t, ln, nil); err != nil {
		return o, err
	}
	if o.inv, err = stat.Fit(t, inv, nil); err != nil {
		return o, err
	}
	o.missLn = o.ln.Chi2 / (sl.Var() * float64(n-1))
	o.missInv = o.inv.Chi2 / (si.Var() * float64(n-1))
	var x, y []float64
	for i := 1; i < n; i++ {
		x = append(x, math.Log((c[i-1]+c[i])/2))
		y = append(y, math.Log((c[i-1]-c[i])/(t[i]-t[i-1])))
	}
	o.order, err = stat.Fit(x, y, nil)
	return o, err
}

// relative divides k of each run by the mean of its temperature. A row is T, run, start pressure, k.
func relative(rows [][]float64) []float64 {
	mean := map[float64]*stat.Sample{}
	for _, r := range rows {
		if mean[r[0]] == nil {
			mean[r[0]] = &stat.Sample{}
		}
		mean[r[0]].Add(r[3])
	}
	y := make([]float64, len(rows))
	for i, r := range rows {
		y[i] = r[3] / mean[r[0]].Mean()
	}
	return y
}

// betweenRuns fits ln k against ln of the start pressure with one slope and one intercept for each temperature. The slope
// is the order minus one.
func betweenRuns(rows [][]float64) (stat.Line, error) {
	mx, my := map[float64]*stat.Sample{}, map[float64]*stat.Sample{}
	for _, r := range rows {
		if mx[r[0]] == nil {
			mx[r[0]], my[r[0]] = &stat.Sample{}, &stat.Sample{}
		}
		mx[r[0]].Add(math.Log(r[2]))
		my[r[0]].Add(math.Log(r[3]))
	}
	free := len(rows) - len(mx) - 1
	if free < 1 {
		return stat.Line{}, fmt.Errorf("too few runs for %d temperatures", len(mx))
	}
	var x, y []float64
	for _, r := range rows {
		x = append(x, math.Log(r[2])-mx[r[0]].Mean())
		y = append(y, math.Log(r[3])-my[r[0]].Mean())
	}
	l, err := stat.Fit(x, y, nil)
	// Fit counts one intercept, and there is one for each temperature.
	l.ErrB *= math.Sqrt(float64(len(rows)-2) / float64(free))
	return l, err
}

// point is one temperature, in °C and in kelvin, with k in 1/s.
type point struct{ C, T, K float64 }

type line struct{ Ea, EaErr, LnA, LnAErr float64 }

func arrhenius(p []point) (line, error) {
	l, err := fitAt(p, math.Inf(1))
	return line{-l.B * gas / 1000, l.ErrB * gas / 1000, l.A, l.ErrA}, err
}

// predict gives k at the temperature t, and the factor of one standard error of a new measurement there: the error of
// the line and the scatter of one point about it.
func predict(p []point, t float64) (k, factor float64, err error) {
	l, err := fitAt(p, t)
	if err != nil {
		return 0, 0, err
	}
	s2 := l.Chi2 / float64(len(p)-2)
	return math.Exp(l.A), math.Exp(math.Sqrt(l.ErrA*l.ErrA + s2)), nil
}

// fitAt fits ln k against 1/T - 1/t with one weight for each temperature, so that A is ln k at t.
func fitAt(p []point, t float64) (stat.Line, error) {
	x, y := make([]float64, len(p)), make([]float64, len(p))
	for i, q := range p {
		x[i], y[i] = 1/q.T-1/t, math.Log(q.K)
	}
	return stat.Fit(x, y, nil)
}
