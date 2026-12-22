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
	for _, want := range []string{"10 mmol/L, closed           6.20", "10 mmol/L, open             7.16"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
}

func TestCurve(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-to", "20", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	got, err := os.ReadFile(filepath.Join(dir, "curve.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(got), "\n"); n != 303 {
		t.Errorf("curve.csv has %d lines, want 303", n)
	}
}

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{"-x"}, {"word"}, {"-base", "0"}, {"-pressure", "-1"}, {"-acid", "-1"}, {"-to", "0", "-out", dir}, {"-to", "1e9", "-out", dir}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
