package bottle

import (
	"fmt"
	"math"
	"sort"
	"strings"
)

// A table is the list of the species as numbers: one row for each species, one place for each stone.
type table struct {
	names  []string
	stones []string
	logK   []float64
	counts [][]float64
	totals []float64
}

// newTable makes the table and looks for faults in the list and in the totals.
func newTable(species []Species, totals map[string]float64) (table, error) {
	t := table{}
	charge := map[string]int{}
	for _, s := range species {
		if len(s.Parts) == 1 && s.Parts[s.Name] == 1 {
			if s.LogK != 0 {
				return t, fmt.Errorf("%s is a building stone and has lg K = %g; expected 0", s.Name, s.LogK)
			}
			t.stones = append(t.stones, s.Name)
			charge[s.Name] = s.Charge
		}
	}
	if len(t.stones) == 0 {
		return t, fmt.Errorf("found no building stone in %d species; a stone is a species made of one of itself", len(species))
	}
	seen := map[string]bool{}
	for i, s := range species {
		if seen[s.Name] {
			return t, fmt.Errorf("row %d: %s stands in the list twice", i+1, s.Name)
		}
		seen[s.Name] = true
		if math.IsNaN(s.LogK) || math.Abs(s.LogK) > 200 {
			return t, fmt.Errorf("row %d, %s: found lg K = %g; expected a number between -200 and 200", i+1, s.Name, s.LogK)
		}
		row := make([]float64, len(t.stones))
		sum, used := 0, 0
		for j, stone := range t.stones {
			count, found := s.Parts[stone]
			if found {
				used++
			}
			row[j] = float64(count)
			sum = sum + count*charge[stone]
		}
		if used < len(s.Parts) {
			return t, fmt.Errorf("row %d, %s: a part of it is no building stone; the stones are %s", i+1, s.Name, strings.Join(t.stones, ", "))
		}
		if sum != s.Charge {
			return t, fmt.Errorf("row %d, %s: its charge is %+d, and its parts together have %+d", i+1, s.Name, s.Charge, sum)
		}
		t.names = append(t.names, s.Name)
		t.logK = append(t.logK, s.LogK)
		t.counts = append(t.counts, row)
	}
	return t.withTotals(totals)
}

// withTotals puts the totals in the order of the stones.
func (t table) withTotals(totals map[string]float64) (table, error) {
	for j, stone := range t.stones {
		total, found := totals[stone]
		if !found {
			return t, fmt.Errorf("found no total for %s", stone)
		}
		if math.IsNaN(total) || math.IsInf(total, 0) {
			return t, fmt.Errorf("the total of %s is %g; expected a number", stone, total)
		}
		mayMiss := false // does a species lack this stone?
		for _, row := range t.counts {
			mayMiss = mayMiss || row[j] < 0
		}
		if total < 0 && !mayMiss {
			return t, fmt.Errorf("the total of %s is %g mol/L, but no species lacks a %s", stone, total, stone)
		}
		if total == 0 && !mayMiss {
			return t, fmt.Errorf("the total of %s is 0; take the species with %s out of the list", stone, stone)
		}
		t.totals = append(t.totals, total)
	}
	if len(totals) > len(t.stones) {
		extra := []string{}
		for name := range totals {
			if !has(t.stones, name) {
				extra = append(extra, name)
			}
		}
		sort.Strings(extra)
		return t, fmt.Errorf("found a total for %s; the stones are %s", strings.Join(extra, ", "), strings.Join(t.stones, ", "))
	}
	return t, nil
}

func has(names []string, name string) bool {
	for _, n := range names {
		if n == name {
			return true
		}
	}
	return false
}

// unknownName says which names of a recipe are not in the list.
func unknownName(species []Species, recipe map[string]float64) error {
	names := []string{}
	for _, s := range species {
		names = append(names, s.Name)
	}
	unknown := []string{}
	for name := range recipe {
		if !has(names, name) {
			unknown = append(unknown, name)
		}
	}
	sort.Strings(unknown)
	return fmt.Errorf("the recipe has %s; the list has only %s", strings.Join(unknown, ", "), strings.Join(names, ", "))
}

// region amounts
// amounts gives the amount of each species when the stones have the logarithms x.
func (t table) amounts(x []float64) []float64 {
	c := make([]float64, len(t.counts))
	for i, row := range t.counts {
		lg := t.logK[i]
		for j, count := range row {
			lg = lg + count*x[j]
		}
		c[i] = math.Pow(10, lg)
	}
	return c
}

// endregion

// region balances
// balances says for each stone how much there is too much of it,
// and how fast this grows when the lg of one of the stones grows.
func (t table) balances(x []float64) ([]float64, [][]float64) {
	tooMuch := make([]float64, len(x))
	slope := make([][]float64, len(x))
	for j, total := range t.totals {
		tooMuch[j] = -total
		slope[j] = make([]float64, len(x))
	}
	for i, c := range t.amounts(x) {
		row := t.counts[i]
		for j := range x {
			tooMuch[j] = tooMuch[j] + row[j]*c
			for k := range x {
				slope[j][k] = slope[j][k] + math.Ln10*row[j]*row[k]*c
			}
		}
	}
	return tooMuch, slope
}

// endregion

// miss compares what is too much with all that was counted. It gives the largest share of all stones.
func (t table) miss(x []float64) float64 {
	tooMuch, _ := t.balances(x)
	counted := make([]float64, len(x))
	for i, c := range t.amounts(x) {
		for j, count := range t.counts[i] {
			counted[j] = counted[j] + math.Abs(count)*c
		}
	}
	largest := 0.0
	for j := range x {
		largest = math.Max(largest, math.Abs(tooMuch[j])/(counted[j]+math.Abs(t.totals[j])))
	}
	return largest
}

// step says how far each logarithm has to move, if all balances were straight lines.
func (t table) step(x []float64) ([]float64, error) {
	tooMuch, slope := t.balances(x)
	size := len(x)
	// One unknown after the other goes out of the equations below it.
	for j := 0; j < size; j++ {
		if !(slope[j][j] > 0) || math.IsInf(slope[j][j], 0) {
			return nil, fmt.Errorf("the balance of %s does not change when the stones change; look at its row and its total", t.stones[j])
		}
		for i := j + 1; i < size; i++ {
			factor := slope[i][j] / slope[j][j]
			for k := j; k < size; k++ {
				slope[i][k] = slope[i][k] - factor*slope[j][k]
			}
			tooMuch[i] = tooMuch[i] - factor*tooMuch[j]
		}
	}
	change := make([]float64, size)
	for j := size - 1; j >= 0; j-- {
		rest := -tooMuch[j]
		for k := j + 1; k < size; k++ {
			rest = rest - slope[j][k]*change[k]
		}
		change[j] = rest / slope[j][j]
	}
	return change, nil
}

// result writes the answer with names.
func (t table) result(x, misses []float64) Result {
	r := Result{Stones: t.stones, Logs: x, Misses: misses, Amounts: map[string]float64{}}
	for i, c := range t.amounts(x) {
		r.Amounts[t.names[i]] = c
	}
	return r
}
