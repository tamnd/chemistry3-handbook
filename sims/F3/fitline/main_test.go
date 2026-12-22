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
	for _, want := range []string{"1000 best lines, each through 5 new points", "0.0866", "8.831", "0.609", "3.18 u_B", "0.950"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
}

func TestLines(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-x", "1, 2,4", "-lines", "50", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	got, err := os.ReadFile(filepath.Join(dir, "lines.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(got), "\n"); n != 52 {
		t.Errorf("lines.csv has %d lines, want 52", n)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-y"}, {"word"}, {"-x", "1,2"}, {"-x", "1,two,3"}, {"-x", "3,3,3"}, {"-u", "0"}, {"-lines", "0"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
	if err := run([]string{"-lines", "1"}, io.Discard); err != nil {
		t.Error(err)
	}
}
