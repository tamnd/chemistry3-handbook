package main

import (
	"fmt"
	"math"
	"os"
	"strings"
	"testing"

	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

const raw = "../../../../data/F5/frere-raw/raw/"

// The counts are from data/F5/frere-raw/fetch.py, which is another program in another language.
func TestRawFiles(t *testing.T) {
	for _, c := range []struct {
		name         string
		rows, mended int
	}{{"vo201.csv", 133, 13}, {"vo401.csv", 160, 40}, {"vo604.csv", 143, 23}} {
		before, err := os.ReadFile(raw + c.name)
		if err != nil {
			t.Fatal(err)
		}
		lines := strings.Split(strings.TrimSuffix(string(before), "\r\n"), "\r\n")
		clean, err := mend(c.name, lines)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		got, err := table.Read(strings.NewReader(strings.Join(clean, "\n")))
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		minutes := got.Columns["time_min"]
		if len(minutes) != c.rows || math.Abs(60*minutes[c.rows-1]-float64(c.rows-1)/2) > 1e-3 {
			t.Errorf("%s: %d rows, the last at %g min", c.name, len(minutes), minutes[len(minutes)-1])
		}
		want := fmt.Sprintf("# mended: the second point was taken out of the times, and there were %d of them", c.mended)
		if !strings.Contains(strings.Join(got.Head, "\n"), want) {
			t.Errorf("%s: the head does not have %q", c.name, want)
		}
	}
}

func TestMendTime(t *testing.T) {
	for field, want := range map[string]string{"1.091.667": "1.091667", "0.991667": "0.991667", "12.000.000": "12.000000", "1.091.667.0": "1.091.667.0"} {
		if got, _ := mendTime(field); got != want {
			t.Errorf("mendTime(%q) = %q, want %q", field, got, want)
		}
	}
}

func TestNothingIsGuessed(t *testing.T) {
	for _, c := range []struct{ lines, want string }{
		{"min;Sample 1\n0.0;0.1\n0.008333;0.2\n0.025;0.3", "row 3: the step is 1.0000 s, and 0.5 s was expected"},
		{"min;Sample 1\n0.0;0.1\n0.008333;0,2", `the mended table cannot be read: line 3, column 2: found "0,2", and a number was expected; is this a decimal comma?`},
		{"min;Sample 1\n0.0", "line 2: found one field, and a time and a reading were expected"},
		{"Title;x", "the mended table cannot be read: line 2: this line is empty, and 2 fields were expected"},
	} {
		clean, err := mend("test", strings.Split(c.lines, "\n"))
		if err == nil || err.Error() != c.want || clean != nil {
			t.Errorf("%q: %v %v; want %s", c.lines, clean, err, c.want)
		}
	}
}
