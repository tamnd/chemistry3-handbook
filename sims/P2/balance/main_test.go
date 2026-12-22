package main

import (
	"bytes"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestCommand(t *testing.T) {
	var b bytes.Buffer
	if err := run([]string{"C2H5OH", "O2", "CO2", "H2O"}, &b); err != nil {
		t.Fatal(err)
	}
	if want := "C2H5OH, O2, CO2, H2O: 1 free\n  C2H5OH + 3 O2 -> 2 CO2 + 3 H2O\n"; b.String() != want {
		t.Errorf("got %q, want %q", b.String(), want)
	}
	for _, bad := range [][]string{{"H2O", "2x"}, {"-no-such-flag"}} {
		if err := run(bad, &b); err == nil {
			t.Errorf("%v gives no error", bad)
		}
	}
}

// The files in out/ are what the program writes now.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	var b bytes.Buffer
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	if strings.Count(b.String(), "free") != len(shown) {
		t.Error("a line is missing:", b.String())
	}
	got, err := os.ReadFile(filepath.Join(dir, "equations.json"))
	if err != nil {
		t.Fatal(err)
	}
	want, err := os.ReadFile(filepath.Join("out", "equations.json"))
	if err != nil {
		t.Fatal(err)
	}
	if !bytes.Equal(got, want) {
		t.Error("out/equations.json is old: run the command of README.md again")
	}
}
