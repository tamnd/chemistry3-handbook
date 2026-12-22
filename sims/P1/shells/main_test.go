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
	got := text(t)
	for _, want := range []string{"11 protons, 11 electrons", "3s", "5.37"} {
		if !strings.Contains(got, want) {
			t.Errorf("no %q in\n%s", want, got)
		}
	}
	if got := text(t, "-charge", "1", "-take", "0"); strings.Contains(got, "3s") || strings.Contains(got, "price") {
		t.Errorf("an ion of sodium without its price:\n%s", got)
	}
}

// From hydrogen to neon the price falls three times with spin, at Li, B and O. Without spin the step at O is gone.
func TestFirst(t *testing.T) {
	if got := strings.Count(text(t, "-first", "10"), "a step down"); got != 3 {
		t.Errorf("%d steps with spin, want 3: Li, B and O", got)
	}
	if got := strings.Count(text(t, "-first", "10", "-spin=false"), "a step down"); got != 2 {
		t.Errorf("%d steps without spin, want 2: Li and B", got)
	}
}

func TestFiles(t *testing.T) {
	dir := t.TempDir()
	text(t, "-atom", "Li", "-out", dir)
	text(t, "-first", "3", "-out", dir)
	for name, lines := range map[string]int{"clouds.csv": 303, "first.csv": 5} {
		got, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if n := strings.Count(string(got), "\n"); n != lines {
			t.Errorf("%s has %d lines, want %d", name, n, lines)
		}
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-x"}, {"word"}, {"-atom", "Xx"}, {"-atom", ""}, {"-take", "12"}, {"-charge", "11"}, {"-first", "37"}, {"-first", "-1"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
