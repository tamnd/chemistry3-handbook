package table

import (
	"bufio"
	"fmt"
	"math"
	"strconv"
	"strings"
)

// spectrum is what the lines of a JCAMP-DX file have told up to now.
type spectrum struct {
	head   []string
	labels map[string]string // the text behind each label, without blanks around it
	rows   []packedRow
}

// packedRow is one line of the packed table: its number in the file, its place x, and its values.
type packedRow struct {
	line   int
	x      float64
	values []int
	steps  bool // the last piece was a step, so the next line begins with a check value
}

// readSpectrum reads a spectrum with the table (X++(Y..Y)). The first line was read already.
// The table that it gives has the columns "x" and "y".
func readSpectrum(line string, lines *bufio.Scanner) (Table, error) {
	s := spectrum{labels: map[string]string{}}
	n := 1
	inTable := false
	for {
		text, _, _ := strings.Cut(line, "$$") // what stands behind $$ is a remark for people
		text = strings.TrimSpace(text)
		switch {
		case strings.HasPrefix(text, "##"):
			name, words, found := strings.Cut(text[2:], "=")
			if !found {
				return Table{}, fmt.Errorf("line %d: found %q, and a label ends with =", n, text)
			}
			name = labelName(name)
			s.labels[name] = strings.TrimSpace(words)
			inTable = name == "XYDATA"
			if inTable && s.labels[name] != "(X++(Y..Y))" {
				return Table{}, fmt.Errorf("line %d: found the table %q, and only (X++(Y..Y)) is read", n, s.labels[name])
			}
			if name == "END" {
				return s.table()
			}
			s.head = append(s.head, line)
		case inTable && text != "":
			row, err := readRow(n, text)
			if err != nil {
				return Table{}, err
			}
			s.rows = append(s.rows, row)
		case !inTable:
			s.head = append(s.head, line)
		}
		if !lines.Scan() {
			break
		}
		n++
		line = lines.Text()
	}
	if err := lines.Err(); err != nil {
		return Table{}, fmt.Errorf("after line %d: %v", n, err)
	}
	return Table{}, fmt.Errorf("after line %d: the file ends without the label ##END=; is a part of it missing?", n)
}

// labelName gives a label in the form in which labels are compared: no blanks, no - / _, only capitals.
func labelName(name string) string {
	for _, sign := range []string{" ", "-", "/", "_"} {
		name = strings.ReplaceAll(name, sign, "")
	}
	return strings.ToUpper(name)
}

// readRow reads one line of the packed table.
func readRow(n int, text string) (packedRow, error) {
	end := 0
	for end < len(text) && (strings.Contains("0123456789.", text[end:end+1]) || (end == 0 && strings.Contains("+-", text[:1]))) {
		end++
	}
	x, err := strconv.ParseFloat(text[:end], 64)
	if err != nil {
		return packedRow{}, fmt.Errorf("line %d: found %q, and a line begins with the place x", n, text[:end])
	}
	pieces, err := Pieces(text[end:])
	if err != nil {
		return packedRow{}, fmt.Errorf("line %d, behind the place x: %v", n, err)
	}
	if len(pieces) == 0 {
		return packedRow{}, fmt.Errorf("line %d: found the place %g, and no value behind it", n, x)
	}
	values, _ := Unpack(text[end:]) // it has no other faults than Pieces
	steps := false
	for _, p := range pieces { // a count goes on with the kind of the piece before it
		steps = p.Kind == "step" || (p.Kind == "count" && steps)
	}
	return packedRow{line: n, x: x, values: values, steps: steps}, nil
}

// label gives the number behind a label.
func (s spectrum) label(name string) (float64, error) {
	words, found := s.labels[name]
	if !found {
		return 0, fmt.Errorf("the label ##%s= is missing", name)
	}
	x, err := number(words)
	if err != nil || words == "" {
		return 0, fmt.Errorf("the label ##%s= has %q, and a number was expected", name, words)
	}
	return x, nil
}

// table makes the columns x and y, and compares them with what the file says of itself.
func (s spectrum) table() (Table, error) {
	want := []string{"FIRSTX", "LASTX", "NPOINTS", "XFACTOR", "YFACTOR"}
	is := map[string]float64{}
	for _, name := range want {
		x, err := s.label(name)
		if err != nil {
			return Table{}, err
		}
		is[name] = x
	}
	all := []int{}
	for i, row := range s.rows {
		if err := placeFits(row, len(all), i > 0 && s.rows[i-1].steps, is); err != nil {
			return Table{}, err
		}
		values := row.values
		if i > 0 && s.rows[i-1].steps {
			last := all[len(all)-1]
			if values[0] != last {
				return Table{}, fmt.Errorf("line %d: the check value is %d, but the values before it end with %d; a sign in line %d is wrong or lost",
					row.line, values[0], last, s.rows[i-1].line)
			}
			values = values[1:] // a check value is no new point
		}
		all = append(all, values...)
	}
	if float64(len(all)) != is["NPOINTS"] {
		return Table{}, fmt.Errorf("found %d values, and the label ##NPOINTS= says %g", len(all), is["NPOINTS"])
	}
	x, y := []float64{}, []float64{}
	for i, value := range all {
		x = append(x, is["FIRSTX"]+float64(i)*stepOf(is))
		y = append(y, float64(value)*is["YFACTOR"])
	}
	return Table{Head: s.head, Names: []string{"x", "y"}, Columns: map[string][]float64{"x": x, "y": y}}, nil
}

// stepOf gives the way from one place x to the next, from the first place, the last one and the count.
func stepOf(is map[string]float64) float64 {
	return (is["LASTX"] - is["FIRSTX"]) / (is["NPOINTS"] - 1)
}

// placeFits looks if the line begins at the place x that its first value should have. A check value
// stands at the place of the last value before it.
func placeFits(row packedRow, before int, check bool, is map[string]float64) error {
	if check {
		before--
	}
	expected := is["FIRSTX"] + float64(before)*stepOf(is)
	found := row.x * is["XFACTOR"]
	if math.Abs(found-expected) > 0.5*math.Abs(stepOf(is)) {
		return fmt.Errorf("line %d: it begins at x = %g, and after %d values x = %.6g was expected",
			row.line, found, before, expected)
	}
	return nil
}
