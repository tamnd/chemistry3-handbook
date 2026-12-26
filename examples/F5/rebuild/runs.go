package rebuild

import (
	"fmt"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

// region run
// Run is one run: the dye in µmol/L at each time in s.
type Run struct {
	Name  float64
	Start float64 // the dye at the first reading
	Times []float64
	Dye   []float64
	Line  int // the line of the first reading in the file
}

// endregion

// perMicromole is how much the absorbance changes when one µmol/L of the dye has reacted.
const perMicromole = 0.015

// columns reads a file and gives the columns with these names.
func columns(name string, names ...string) ([][]float64, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	read, err := table.Read(file)
	if err != nil {
		return nil, fmt.Errorf("%s: %v", name, err)
	}
	result := [][]float64{}
	for _, column := range names {
		numbers, err := read.Column(column)
		if err != nil {
			return nil, fmt.Errorf("%s: %v", name, err)
		}
		result = append(result, numbers)
	}
	return result, nil
}

// Read reads runs.csv and readings.csv of a folder, and leaves out the first readings of each run, skip of them.
func Read(folder string, skip int) ([]Run, error) {
	ends, err := columns(folder+"/runs.csv", "run", "absorbance_end")
	if err != nil {
		return nil, err
	}
	readings, err := columns(folder+"/readings.csv", "run", "time_s", "absorbance")
	if err != nil {
		return nil, err
	}
	runs := []Run{}
	// region read
	for i, name := range ends[0] {
		run := Run{Name: name}
		for j, owner := range readings[0] {
			if owner != name {
				continue
			}
			dye := (ends[1][i] - readings[2][j]) / perMicromole
			if len(run.Dye) == 0 {
				run.Start, run.Line = dye, j+2 // line 1 has the names
			}
			run.Times = append(run.Times, readings[1][j])
			run.Dye = append(run.Dye, dye)
		}
		runs = append(runs, run)
	}
	// endregion
	for i, run := range runs {
		if skip < 0 || len(run.Dye) < skip+2 {
			return nil, fmt.Errorf("%s/readings.csv: run %.0f has %d readings and %d are to be left out, and 2 or more must stay",
				folder, run.Name, len(run.Dye), skip)
		}
		runs[i] = run.Later(skip)
	}
	return runs, nil
}

// region later
// Later leaves out the first n readings of a run. The clock starts again at the first reading that stays.
func (r Run) Later(n int) Run {
	later := Run{Name: r.Name, Start: r.Dye[n], Line: r.Line + n}
	for i := n; i < len(r.Times); i++ {
		later.Times = append(later.Times, r.Times[i]-r.Times[n])
		later.Dye = append(later.Dye, r.Dye[i])
	}
	return later
}

// endregion

// region after
// After gives the dye that is left after t seconds, on a straight line between two readings.
// It also gives the line of the reading before.
func (r Run) After(t float64) (float64, int, error) {
	for i := 1; i < len(r.Times); i++ {
		if r.Times[i] >= t {
			part := (t - r.Times[i-1]) / (r.Times[i] - r.Times[i-1])
			return r.Dye[i-1] + part*(r.Dye[i]-r.Dye[i-1]), r.Line + i - 1, nil
		}
	}
	return 0, 0, fmt.Errorf("run %.0f ends after %.1f s, and %.1f s were expected", r.Name, r.Times[len(r.Times)-1], t)
}

// endregion
