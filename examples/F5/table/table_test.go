package table

import (
	"math"
	"os"
	"slices"
	"strings"
	"testing"
)

// The 53 values of the test example of the standard, typed from its Table VI in the form with a fixed length.
var example = []int{0, 0, 0, 0, 2, 4, 4, 4, 7, 5, 4, 4, 5, 5, 7, 10, 11, 11, 6, 5, 7, 6, 9, 9, 7, 10, 10, 9, 10, 11, 12, 15, 16, 16, 14, 17,
	38, 38, 35, 38, 42, 47, 54, 59, 66, 75, 78, 88, 96, 104, 110, 121, 128}

const packed = "@VKT%TLkj%J%KLJ%njKjL%kL%jJULJ%kLK1%lLMNPNPRLJ0QTOJ1P"

const labels = "##TITLE= test\n##JCAMP-DX= 4.24\n##DATA TYPE= INFRARED SPECTRUM\n##XUNITS= 1/CM\n##YUNITS= ABSORBANCE\n" +
	"##FIRSTX= 599.860\n##LASTX= 700.158\n##NPOINTS= 53\n##XFACTOR= 1.0\n##YFACTOR= 0.001\n##XYDATA= (X++(Y..Y))\n"

func TestStandardExample(t *testing.T) {
	if len(packed) != 53 {
		t.Fatalf("the packed line has %d signs, want 53", len(packed))
	}
	values, err := Unpack(packed)
	if err != nil || !slices.Equal(values, example) {
		t.Fatalf("Unpack = %v, %v", values, err)
	}
	plain := " 0 0 0 0 2 4 4 4 7 5 4 4 5 5 7 10 11 11 6 5 7 6 9 9 7\n648.081 10 10 9 10 11 12 15 16 16 14 17 38 38 35 38 42 47 54\n" +
		"682.799 59 66 75 78 88 96 104 110 121 128\n"
	for name, body := range map[string]string{
		"packed": "599.860" + packed + "\n700.158A28       $$ checkpoint\n##END=\n",
		"plain":  "599.860" + plain + "##END=\n",
	} {
		table, err := Read(strings.NewReader(labels + body))
		if err != nil {
			t.Fatalf("%s: %v", name, err)
		}
		x, _ := table.Column("x")
		y, _ := table.Column("y")
		if len(x) != 53 || len(y) != 53 || math.Abs(y[52]-0.128) > 1e-12 || math.Abs(x[52]-700.158) > 1e-9 || math.Abs(x[1]-x[0]-1.92881) > 1e-5 {
			t.Errorf("%s: %d places and %d values, the last at %g is %g", name, len(x), len(y), x[len(x)-1], y[len(y)-1])
		}
		if len(table.Head) != 11 {
			t.Errorf("%s: the head has %d lines, want 11", name, len(table.Head))
		}
	}
}

// The values were found by hand; the first line is an example of the plan of the volume, the last ones are Table VIIb of the
// standard: 1 2 3 3 2 1 0 -1 -2 -3 in five forms.
func TestUnpack(t *testing.T) {
	tenth := []int{1, 2, 3, 3, 2, 1, 0, -1, -2, -3}
	for line, want := range map[string][]int{
		"A02K5J2%j1TL":            {102, 127, 139, 139, 128, 117, 120},
		"C0J1TkLl":                {30, 41, 52, 50, 53, 50},
		"B5K4J1%j3TkN":            {25, 49, 60, 60, 47, 34, 32, 37},
		"@S5":                     {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
		"A5T":                     {15, 15},
		"+12+15-3":                {12, 15, -3},
		" 12 15 -3":               {12, 15, -3},
		"A2A5c":                   {12, 15, -3},
		"+1+2+3+3+2+1+0-1-2-3":    tenth,
		" 1 2 3 3 2 1 0 -1 -2 -3": tenth,
		"ABCCBA@abc":              tenth,
		"AJJ%jjjjjj":              tenth,
		"AJT%jX":                  tenth,
	} {
		got, err := Unpack(line)
		if err != nil || !slices.Equal(got, want) {
			t.Errorf("Unpack(%q) = %v, %v; want %v", line, got, err, want)
		}
	}
}

func TestBadPackedLines(t *testing.T) {
	for line, want := range map[string]string{
		"K5":          `position 1: found the step "K5", but a line begins with a value`,
		"T":           `position 1: found the count "T", but a line begins with a value`,
		"A0?":         `position 3: found "?", which begins no value, no step and no count`,
		"A0t":         `position 3: found "t", which begins no value, no step and no count`,
		"A1 ":         `position 3: found " ", and no number behind it`,
		"A1--2":       `position 3: found "-", and no number behind it`,
		"A1234567890": `position 1: found a piece with 11 signs; at most 9 are read`,
		"A1s9999999":  `position 3: found the count 99999999; a count is from 1 to 1000000`,
		"A1J5S":       "",
	} {
		_, err := Unpack(line)
		if (err == nil && want != "") || (err != nil && err.Error() != want) {
			t.Errorf("Unpack(%q): %v; want %s", line, err, want)
		}
	}
}

func TestBadSpectra(t *testing.T) {
	good := labels + "599.860" + packed + "\n700.158A28\n##END=\n"
	for _, c := range []struct{ old, new, want string }{
		{"LK1%", "LK%", "line 13: the check value is 128, but the values before it end with 109; a sign in line 12 is wrong or lost"},
		{"700.158A28\n", "", ""},
		{"700.158A28\n", "690.0A28\n", "line 13: it begins at x = 690, and after 52 values x = 700.158 was expected"},
		{"NPOINTS= 53", "NPOINTS= 54", "line 13: it begins at x = 700.158, and after 52 values x = 698.266 was expected"},
		{"J1P\n700.158A28\n", "J1\n", "found 52 values, and the label ##NPOINTS= says 53"},
		{"##YFACTOR= 0.001\n", "", "the label ##YFACTOR= is missing"},
		{"##YFACTOR= 0.001\n", "##YFACTOR=\n", `the label ##YFACTOR= has "", and a number was expected`},
		{"##END=\n", "", "after line 13: the file ends without the label ##END=; is a part of it missing?"},
		{"(X++(Y..Y))", "(XY..XY)", `line 11: found the table "(XY..XY)", and only (X++(Y..Y)) is read`},
		{"##JCAMP-DX= 4.24", "##JCAMP-DX 4.24", `line 2: found "##JCAMP-DX 4.24", and a label ends with =`},
		{"599.860@", "@", `line 12: found "", and a line begins with the place x`},
		{"599.860@V", "599.860$V", `line 12, behind the place x: position 1: found "$", which begins no value, no step and no count`},
	} {
		if strings.Count(good, c.old) != 1 {
			t.Fatalf("%q does not stand once in the good file", c.old)
		}
		_, err := Read(strings.NewReader(strings.Replace(good, c.old, c.new, 1)))
		if (err == nil && c.want != "") || (err != nil && err.Error() != c.want) {
			t.Errorf("%q for %q: %v; want %s", c.new, c.old, err, c.want)
		}
	}
}

func TestRead(t *testing.T) {
	for _, between := range []string{";", "\t", ",", "   "} {
		text := strings.ReplaceAll("# made by hand\n#\ntime|signal\n0|1.5\n0.5|-2e-3\n", "|", between)
		table, err := Read(strings.NewReader(text))
		if err != nil {
			t.Fatalf("with %q: %v", between, err)
		}
		signal, err := table.Column("signal")
		if err != nil || !slices.Equal(signal, []float64{1.5, -0.002}) || len(table.Head) != 2 || !slices.Equal(table.Names, []string{"time", "signal"}) {
			t.Errorf("with %q: %v %v", between, table, err)
		}
		if _, err := table.Column("Signal"); err == nil || err.Error() != `there is no column "Signal"; the names are ["time" "signal"]` {
			t.Errorf("a wrong name gives %v", err)
		}
	}
}

func TestLineEnds(t *testing.T) { // an instrument on Windows ends each line with two signs
	table, err := Read(strings.NewReader("a;b\r\n1;2\r\n3;\r\n4;nan\r\n"))
	if err != nil || table.Columns["b"][0] != 2 || !math.IsNaN(table.Columns["b"][1]) || !math.IsNaN(table.Columns["b"][2]) {
		t.Errorf("%v %v", table, err)
	}
}

func TestBadTables(t *testing.T) {
	for text, want := range map[string]string{
		"a;b\n1;2\n\n3;4\n":  "line 3: this line is empty, and 2 fields were expected",
		"a;b\n1;2;3\n":       "line 2: found 3 fields, and there are 2 names",
		"a,b\n1,5,2,5\n":     "line 2: found 4 fields, and there are 2 names; is the comma also the decimal sign?",
		"0;1\n1;2\n":         "line 1: found numbers, and the names of the columns were expected",
		"a;a\n1;2\n":         `line 1, column 2: the name "a" was there before`,
		"a;\n1;2\n":          "line 1, column 2: this column has no name",
		"a;b\n1;2 mV\n":      `line 2, column 2: found "2 mV", and a number was expected`,
		"a;b\n1;3,14\n":      `line 2, column 2: found "3,14", and a number was expected; is this a decimal comma?`,
		"a;b\n1;1.091.667\n": `line 2, column 2: found "1.091.667", and a number was expected; it has 2 points, and one is allowed`,
		"a;b\n1;Inf\n":       `line 2, column 2: found "Inf", and a number was expected`,
		"a;b\n1;0x1p-2\n":    `line 2, column 2: found "0x1p-2", and a number was expected`,
		"a;b\n1;1e999\n":     `line 2, column 2: found "1e999", and a number was expected`,
		"":                   "after line 0: the file ends, and no line has the names of the columns",
		"# only a head\n":    "after line 1: the file ends, and no line has the names of the columns",
		"a;b\n":              "after line 1: the file ends, and it has names but no numbers",
		"\n":                 "line 1: this line is empty, and the names of the columns were expected",
	} {
		table, err := Read(strings.NewReader(text))
		if err == nil || err.Error() != want || table.Columns != nil {
			t.Errorf("Read(%q): %v %v; want %s", text, table, err, want)
		}
	}
}

func TestMean(t *testing.T) {
	mean, gaps := Mean([]float64{0.42, 0.48, math.NaN(), 0.52, 0.58})
	if math.Abs(mean-0.50) > 1e-12 || gaps != 1 {
		t.Errorf("the mean is %g with %d gaps, want 0.50 with 1", mean, gaps)
	}
}

// The files of the chapter do what the text says of them.
func TestFilesOfTheChapter(t *testing.T) {
	for name, want := range map[string]string{
		"03-ten-lines.csv":     `line 8, column 2: found "42,9", and a number was expected; is this a decimal comma?`,
		"03-gap.csv":           "",
		"03-comma.csv":         `line 3, column 1: found "0,0", and a number was expected; is this a decimal comma?`,
		"03-blanks.txt":        "line 4: found 2 fields, and there are 3 names",
		"03-slipped.csv":       "",
		"03-sample-first.csv":  "",
		"03-sample-second.csv": "",
	} {
		file, err := os.Open("../data/" + name)
		if err != nil {
			t.Fatal(err)
		}
		_, err = Read(file)
		file.Close()
		if (err == nil && want != "") || (err != nil && err.Error() != want) {
			t.Errorf("%s: %v; want %s", name, err, want)
		}
	}
}

// Whatever comes in, the reader gives a table with columns of one length, or an error and no numbers.
func FuzzRead(f *testing.F) {
	f.Add("a;b\n1;2\n")
	f.Add(labels + "599.860" + packed + "\n700.158A28\n##END=\n")
	f.Add("##XYDATA=(X++(Y..Y))\n1A\n##END=\n")
	f.Fuzz(func(t *testing.T, text string) {
		table, err := Read(strings.NewReader(text))
		if err != nil {
			if table.Columns != nil {
				t.Errorf("%q: an error and numbers", text)
			}
			return
		}
		rows := len(table.Columns[table.Names[0]])
		for _, name := range table.Names {
			if len(table.Columns[name]) != rows {
				t.Errorf("%q: columns of different length", text)
			}
		}
	})
}
