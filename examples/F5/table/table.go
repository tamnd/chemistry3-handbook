// Package table reads a text file with columns of numbers, as a program or an instrument saves it.
// It also reads a spectrum in the packed form of JCAMP-DX.
package table

import (
	"bufio"
	"fmt"
	"io"
	"math"
	"strings"
)

// region table
// Table is a table in memory: what stood above it, the names, and the numbers.
type Table struct {
	Head    []string             // the lines before the names, as they stand in the file
	Names   []string             // the names of the columns, from left to right
	Columns map[string][]float64 // the numbers of each column, from the first row to the last
}

// Column gives the numbers of the column with this name.
func (t Table) Column(name string) ([]float64, error) {
	numbers, found := t.Columns[name]
	if !found {
		return nil, fmt.Errorf("there is no column %q; the names are %q", name, t.Names)
	}
	return numbers, nil
}

// endregion

// Read reads a table. Lines with a # in front are the head, the next line has the names of
// the columns, and each line after it is a row of numbers.
func Read(r io.Reader) (Table, error) {
	t := Table{Columns: map[string][]float64{}}
	between := "" // the sign that stands between two fields
	n := 0        // the number of the line
	lines := bufio.NewScanner(r)
	for lines.Scan() {
		n++
		line := lines.Text()
		var err error
		// region switch
		switch {
		case n == 1 && strings.HasPrefix(line, "##"):
			return readSpectrum(line, lines)
		case len(t.Names) == 0 && strings.HasPrefix(line, "#"):
			t.Head = append(t.Head, line)
		case len(t.Names) == 0:
			between = separator(line)
			t.Names = cut(line, between)
			err = t.checkNames(n)
		case strings.TrimSpace(line) == "":
			err = fmt.Errorf("line %d: this line is empty, and %d fields were expected", n, len(t.Names))
		default:
			err = t.addRow(n, cut(line, between), between)
		}
		if err != nil {
			return Table{}, err
		}
		// endregion
	}
	return t.checkEnd(n, lines.Err())
}

// region cut
// separator looks for the sign that stands between the names of the columns.
func separator(names string) string {
	for _, sign := range []string{";", "\t", ","} {
		if strings.Contains(names, sign) {
			return sign
		}
	}
	return " " // one blank or many
}

// cut gives the fields of a line.
func cut(line, between string) []string {
	if between == " " {
		return strings.Fields(line)
	}
	fields := strings.Split(line, between)
	for i := range fields {
		fields[i] = strings.TrimSpace(fields[i])
	}
	return fields
}

// endregion

// region row
// addRow adds the fields of line n to the columns.
func (t Table) addRow(n int, fields []string, between string) error {
	if len(fields) != len(t.Names) {
		return fmt.Errorf("line %d: found %d fields, and there are %d names%s",
			n, len(fields), len(t.Names), whyFields(fields, len(t.Names), between))
	}
	for i, field := range fields {
		x, err := number(field)
		if err != nil {
			return fmt.Errorf("line %d, column %d: %v", n, i+1, err)
		}
		name := t.Names[i]
		t.Columns[name] = append(t.Columns[name], x)
	}
	return nil
}

// endregion

// whyFields asks a question about the most likely reason for a wrong number of fields.
func whyFields(fields []string, want int, between string) string {
	if between == "," && len(fields) == 2*want {
		return "; is the comma also the decimal sign?"
	}
	return ""
}

// checkNames looks at the line of the names. A column needs a name, and no two have the same.
func (t Table) checkNames(n int) error {
	seen := map[string]bool{}
	numbers := 0
	for i, name := range t.Names {
		if name == "" {
			return fmt.Errorf("line %d, column %d: this column has no name", n, i+1)
		}
		if seen[name] {
			return fmt.Errorf("line %d, column %d: the name %q was there before", n, i+1, name)
		}
		seen[name] = true
		if _, err := number(name); err == nil {
			numbers++
		}
	}
	if len(t.Names) == 0 {
		return fmt.Errorf("line %d: this line is empty, and the names of the columns were expected", n)
	}
	if numbers == len(t.Names) {
		return fmt.Errorf("line %d: found numbers, and the names of the columns were expected", n)
	}
	return nil
}

// checkEnd looks at the whole table when the last line was read.
func (t Table) checkEnd(n int, err error) (Table, error) {
	switch {
	case err != nil:
		return Table{}, fmt.Errorf("after line %d: %v", n, err)
	case len(t.Names) == 0:
		return Table{}, fmt.Errorf("after line %d: the file ends, and no line has the names of the columns", n)
	case len(t.Columns) == 0:
		return Table{}, fmt.Errorf("after line %d: the file ends, and it has names but no numbers", n)
	}
	return t, nil
}

// region mean
// Mean gives the mean of the numbers that are there, and how many are missing.
func Mean(numbers []float64) (float64, int) {
	sum := 0.0
	gaps := 0
	for _, x := range numbers {
		if math.IsNaN(x) {
			gaps++
			continue
		}
		sum = sum + x
	}
	return sum / float64(len(numbers)-gaps), gaps
}

// endregion
