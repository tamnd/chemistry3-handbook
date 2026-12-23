package main

import (
	"os"
	"strings"
	"testing"
)

func TestRead(t *testing.T) {
	file, err := os.Open("../../../../data/P2/scripps-o2-mlo/extract/yearly.csv")
	if err != nil {
		t.Fatal(err)
	}
	years, oxygen, err := read(file)
	if err != nil || len(years) != 35 || years[0] != 1991 || oxygen[0] != -108.5 || years[34] != 2025 || oxygen[34] != -845.7 {
		t.Errorf("%d years, %v, want 35 years from 1991 with -108.5 to 2025 with -845.7", len(years), err)
	}
}

func TestReadRefuses(t *testing.T) {
	for text, want := range map[string]string{
		"head\n1991,7,7,-108.5\n":        "line 2 has 4 cells, wanted 5",
		"head\n1991,7,7,nothing,355.6\n": "line 2 has no number in cell 1 or in cell 4",
	} {
		if _, _, err := read(strings.NewReader(text)); err == nil || err.Error() != want {
			t.Errorf("the message is %v, want %q", err, want)
		}
	}
}
