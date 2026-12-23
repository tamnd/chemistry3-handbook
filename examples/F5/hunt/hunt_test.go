package hunt

import (
	"bytes"
	"os"
	"strings"
	"testing"
)

// The atoms were counted with a pencil. The letters are the copies that must show a red lamp.
var good = []struct {
	c   Case
	red string
}{
	{Case{"H2O", map[string]int{"H": 2, "O": 1}}, ""},
	{Case{"NaCl", map[string]int{"Na": 1, "Cl": 1}}, "d"},
	{Case{"C12H22O11", map[string]int{"C": 12, "H": 22, "O": 11}}, "g"},
	{Case{"Ca(OH)2", map[string]int{"Ca": 1, "O": 2, "H": 2}}, "cdh"},
	{Case{"CH3COOH", map[string]int{"C": 2, "H": 4, "O": 2}}, "a"},
	{Case{"CuSO4·5H2O", map[string]int{"Cu": 1, "S": 1, "O": 9, "H": 10}}, "df"},
	{Case{"Al2(SO4)3", map[string]int{"Al": 2, "S": 3, "O": 12}}, "cdh"},
}

var bad = []struct{ text, red string }{
	{"Water", "b"},
	{"Ca(OH2", "e"},
}

func TestWhichLampIsRed(t *testing.T) {
	for _, x := range good {
		red := ""
		for _, copy := range Copies {
			if copy.Good(x.c) != "" {
				red += copy.Name
			}
		}
		if red != x.red {
			t.Errorf("%s: red are %q, want %q", x.c.Text, red, x.red)
		}
	}
	for _, x := range bad {
		red := ""
		for _, copy := range Copies {
			if copy.Bad(x.text) != "" {
				red += copy.Name
			}
		}
		if red != x.red {
			t.Errorf("%s: red are %q, want %q", x.text, red, x.red)
		}
	}
}

// Each copy differs from the right parser in few lines, and the right one has not changed without them.
func TestOneMistakeEach(t *testing.T) {
	want := lines(t, "right")
	for _, copy := range Copies[1:] {
		changed := 0
		have := lines(t, copy.Name)
		for _, line := range have {
			if !contains(want, line) {
				changed++
			}
		}
		most := 4
		if copy.Name == "mine" {
			most = 0
		}
		if changed > most || len(have) > len(want)+3 || len(have) < len(want)-3 {
			t.Errorf("copy %s has %d changed lines, and %d lines for %d", copy.Name, changed, len(have), len(want))
		}
	}
}

func lines(t *testing.T, name string) []string {
	t.Helper()
	body, err := os.ReadFile(name + "/parser.go")
	if err != nil {
		t.Fatal(err)
	}
	var all []string
	for _, line := range strings.Split(string(bytes.TrimSpace(body)), "\n") {
		line = strings.TrimSpace(line)
		if line == "" || strings.HasPrefix(line, "//") || strings.HasPrefix(line, "package") {
			continue
		}
		all = append(all, line)
	}
	return all
}

func contains(all []string, line string) bool {
	for _, x := range all {
		if x == line {
			return true
		}
	}
	return false
}
