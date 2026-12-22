package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestPrint(t *testing.T) {
	var b bytes.Buffer
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	for _, want := range []string{"1000 tests of 10 pours", "97.60", "2.700", "0.854"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
}

func TestTests(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-strokes", "10", "-slip", "0.1", "-line", "0.1", "-tests", "50", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	got, err := os.ReadFile(filepath.Join(dir, "tests.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(got), "\n"); n != 52 {
		t.Errorf("tests.csv has %d lines, want 52", n)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-x"}, {"word"}, {"-n", "1"}, {"-slip", "0"}, {"-strokes", "0"}, {"-tests", "0"}, {"-line", "200"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
	if err := run([]string{"-tests", "1"}, io.Discard); err != nil {
		t.Error(err)
	}
}
