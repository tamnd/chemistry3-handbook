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
	for _, want := range []string{"100 ions in the water, 300 in the layer, 100 painted", "     0            100              0             100.0            100", "61.7", "the layer has about"} {
		if !strings.Contains(got, want) {
			t.Errorf("no %q in\n%s", want, got)
		}
	}
	if got := text(t, "-games", "20"); !strings.Contains(got, "in 20 games") || !strings.Contains(got, "3.76") {
		t.Errorf("many games:\n%s", got)
	}
	if got := text(t, "-painted", "0"); strings.Contains(got, "about") {
		t.Errorf("a layer from no marks:\n%s", got)
	}
}

func TestFile(t *testing.T) {
	dir := t.TempDir()
	text(t, "-minutes", "12", "-out", dir)
	got, err := os.ReadFile(filepath.Join(dir, "marks.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(got), "\n"); n != 15 {
		t.Errorf("marks.csv has %d lines, want 15", n)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-x"}, {"word"}, {"-water", "0"}, {"-painted", "101"}, {"-painted", "-2"}, {"-swap", "101"}, {"-minutes", "0"}, {"-every", "0"}, {"-games", "0"}, {"-water", "100000", "-games", "10000"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
