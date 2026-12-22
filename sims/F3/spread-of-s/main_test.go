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
	for _, want := range []string{"1000 samples of 3 readings", "0.886", "0.632", "0.221", "0.523"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
}

func TestBars(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-n", "10", "-samples", "50", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	got, err := os.ReadFile(filepath.Join(dir, "bars.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(got), "\n"); n != 82 {
		t.Errorf("bars.csv has %d lines, want 82", n)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-x"}, {"word"}, {"-n", "1"}, {"-n", "101"}, {"-samples", "0"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
	if err := run([]string{"-samples", "1"}, io.Discard); err != nil {
		t.Error(err)
	}
}
