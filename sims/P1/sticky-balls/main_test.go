package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func text(t *testing.T, args ...string) string {
	t.Helper()
	var b bytes.Buffer
	if err := run(args, &b); err != nil {
		t.Fatal(err)
	}
	return b.String()
}

func TestPrint(t *testing.T) {
	quick := []string{"-atoms", "50", "-rounds", "200", "-kelvin", "300, 600"}
	got := text(t, quick...)
	for _, want := range []string{"50 atoms", "  300    49.9", "  600    99.8", "0.948", "cancel at 489 K"} {
		if !strings.Contains(got, want) {
			t.Errorf("no %q in\n%s", want, got)
		}
	}
	if text(t, quick...) != got {
		t.Error("the same seed gives another text")
	}
	if text(t, append(quick, "-seed", "2")...) == got {
		t.Error("another seed gives the same text")
	}
}

func TestFile(t *testing.T) {
	dir := t.TempDir()
	text(t, "-atoms", "20", "-rounds", "100", "-out", dir)
	b, err := os.ReadFile(filepath.Join(dir, "pressure.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Count(string(b), "\n"); got < 7 {
		t.Errorf("%d lines in the file", got)
	}
}

func TestBad(t *testing.T) {
	for _, args := range [][]string{{"-kelvin", "warm"}, {"-kelvin", ""}, {"-kelvin", "10"}, {"-rounds", "1"}, {"-atoms", "0"}, {"-atoms", "5000"}, {"-room", "0.01"}, {"-room", "NaN"}, {"-depth", "0"}, {"-bottom", "1"}, {"argon"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v is taken", args)
		}
	}
}
