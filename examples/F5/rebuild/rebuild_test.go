package rebuild

import (
	"math"
	"os"
	"strings"
	"testing"
)

const data = "../../../data/P4/frere-enzyme/extract"

// read reads the eighteen runs, or it ends the test.
func read(t *testing.T) []Run {
	runs, err := Read(data, 0)
	if err != nil {
		t.Fatal(err)
	}
	return runs
}

// The three numbers were computed with the hash functions of Python.
func TestSum(t *testing.T) {
	for text, want := range map[string]string{"H2O": "04efabdc", "H20": "fecf1550", "H2O\n": "a35f9603"} {
		name := t.TempDir() + "/text"
		if err := os.WriteFile(name, []byte(text), 0o644); err != nil {
			t.Fatal(err)
		}
		sum, err := Sum(name)
		if err != nil || len(sum) != 64 || sum[:8] != want {
			t.Errorf("%q: %s, %v, and %s was expected", text, sum, err, want)
		}
	}
}

func TestCompare(t *testing.T) {
	folder := t.TempDir()
	os.WriteFile(folder+"/a", []byte("H2O"), 0o644)
	sum, _ := Sum(folder + "/a")
	os.WriteFile(folder+"/list", []byte(sum+"  a\n"), 0o644)
	if err := Compare(folder, folder+"/list", "a"); err != nil {
		t.Error(err)
	}
	os.WriteFile(folder+"/a", []byte("H20"), 0o644)
	err := Compare(folder, folder+"/list", "a")
	if err == nil {
		t.Fatal("another text, and no error")
	}
	want := folder + "/a: its checksum begins with fecf1550, and this is not in " + folder + "/list; is it another version?"
	if err.Error() != want {
		t.Errorf("%v\nand expected was\n%s", err, want)
	}
}

// The cases were computed with a Python program that shares no line with this one.
func TestRates(t *testing.T) {
	runs := read(t)
	if len(runs) != 18 {
		t.Fatalf("%d runs, and 18 were expected", len(runs))
	}
	rates, err := Rates(runs, 48.9)
	if err != nil {
		t.Fatal(err)
	}
	mean := map[int]float64{}
	for _, r := range rates {
		mean[int(r.Name)/100] += r.Mean
	}
	for group, want := range map[int]float64{2: 5 * 6.87, 4: 4 * 12.08, 6: 4 * 15.85, 8: 2 * 18.98, 10: 3 * 21.71} {
		if math.Abs(mean[group]-want) > 0.03 {
			t.Errorf("group %d: the sum of the rates is %.3f, and %.3f was expected", group, mean[group], want)
		}
	}
	line, err := Straight(rates)
	if err != nil || math.Abs(line.P[0]-29.1) > 0.05 || math.Abs(line.P[1]-32.3) > 0.05 {
		t.Errorf("straight line: %v, %v", line.P, err)
	}
	if _, err := Rates(runs, 70); err == nil || !strings.Contains(err.Error(), "run 201 ends after 66.0 s, and 70.0 s were expected") {
		t.Errorf("after 70 s: %v", err)
	}
}

// The three numbers were computed with a Python program of its own for the fit.
func TestWhole(t *testing.T) {
	runs := read(t)
	r, err := Whole(runs)
	if err != nil {
		t.Fatal(err)
	}
	for i, want := range []float64{30.2228, 33.0346 / 60} {
		if math.Abs(r.P[i]/want-1) > 1e-5 {
			t.Errorf("P[%d] = %.6f, and %.6f was expected", i, r.P[i], want)
		}
	}
	// The order of the runs must not change the answer.
	back := []Run{}
	for i := range runs {
		back = append(back, runs[len(runs)-1-i])
	}
	b, err := Whole(back)
	if err != nil || math.Abs(b.P[0]/r.P[0]-1) > 1e-6 {
		t.Errorf("from the last run to the first: %v, %v", b.P, err)
	}
}

// Without the first reading of each run, and with the clock set back, Python gives these two numbers.
func TestLater(t *testing.T) {
	runs, err := Read(data, 1)
	if err != nil {
		t.Fatal(err)
	}
	r, err := Whole(runs)
	if err != nil {
		t.Fatal(err)
	}
	for i, want := range []float64{29.8301, 32.7998 / 60} {
		if math.Abs(r.P[i]/want-1) > 1e-5 {
			t.Errorf("P[%d] = %.6f, and %.6f was expected", i, r.P[i], want)
		}
	}
	if runs[0].Line != 3 || len(runs[0].Times) != 22 || runs[0].Times[0] != 0 {
		t.Errorf("run 201 begins at line %d with %d readings at %v s", runs[0].Line, len(runs[0].Times), runs[0].Times[0])
	}
}

func TestBadFolder(t *testing.T) {
	if _, err := Read(t.TempDir(), 0); err == nil {
		t.Error("an empty folder, and no error")
	}
	folder := t.TempDir()
	os.WriteFile(folder+"/runs.csv", []byte("run,start_uM,absorbance_end\n1,10,0.2\n"), 0o644)
	os.WriteFile(folder+"/readings.csv", []byte("run,time_s,absorbance\n1,0.0,0.05\n"), 0o644)
	_, err := Read(folder, 0)
	if err == nil || !strings.HasSuffix(err.Error(), "run 1 has 1 readings and 0 are to be left out, and 2 or more must stay") {
		t.Errorf("one reading: %v", err)
	}
	for _, skip := range []int{-1, 99} {
		if _, err := Read(data, skip); err == nil {
			t.Errorf("%d readings left out, and no error", skip)
		}
	}
}

// Clear takes away the files of the list and leaves all others.
func TestClear(t *testing.T) {
	folder := t.TempDir()
	os.WriteFile(folder+"/table.txt", []byte("old"), 0o644)
	os.WriteFile(folder+"/notebook.txt", []byte("measured"), 0o644)
	if err := Clear(folder); err != nil {
		t.Fatal(err)
	}
	if _, err := os.Stat(folder + "/table.txt"); err == nil {
		t.Error("table.txt is still there")
	}
	if _, err := os.Stat(folder + "/notebook.txt"); err != nil {
		t.Error("notebook.txt is gone, and no program made it")
	}
}

// Two rebuilds must give the same five files, letter by letter.
func TestTwice(t *testing.T) {
	runs := read(t)
	rates, err := Rates(runs, 48.9)
	if err != nil {
		t.Fatal(err)
	}
	sums := []string{}
	for range 2 {
		folder := t.TempDir()
		uK, uV, err := Bags(runs, 1921, 5)
		if err != nil {
			t.Fatal(err)
		}
		constants, err := Constants(runs, rates, uK, uV)
		if err != nil {
			t.Fatal(err)
		}
		if err := Write(folder, rates, constants); err != nil {
			t.Fatal(err)
		}
		all := ""
		for _, name := range Made {
			sum, err := Sum(folder + "/" + name)
			if err != nil {
				t.Fatal(err)
			}
			all = all + sum
		}
		sums = append(sums, all)
	}
	if sums[0] != sums[1] {
		t.Error("the second rebuild gave another file")
	}
}

// The largest number of looks for n steps is the smallest m with 2^m at least n.
func TestFirstBad(t *testing.T) {
	for _, n := range []int{1, 2, 3, 10, 16, 17} {
		most := 0
		for bad := 1; bad <= n; bad++ {
			step, looks := FirstBad(n, func(step int) bool { return step < bad })
			if step != bad {
				t.Errorf("%d steps, bad from %d on, and %d was found", n, bad, step)
			}
			most = max(most, len(looks))
		}
		if want := int(math.Ceil(math.Log2(float64(n)))); most != want {
			t.Errorf("%d steps took %d looks, and %d were expected", n, most, want)
		}
	}
}
