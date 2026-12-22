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
	for _, want := range []string{"6 air changes", "10.0", "0.368", "0.135", "no advice for a real spill"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
	if strings.Contains(b.String(), "corner") {
		t.Errorf("a corner without the flag:\n%s", b.String())
	}
}

func TestOut(t *testing.T) {
	dir := t.TempDir()
	var b bytes.Buffer
	if err := run([]string{"-n", "20", "-corner", "0.1", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "no advice for a real spill") {
		t.Errorf("the last line is missing:\n%s", b.String())
	}
	got, err := os.ReadFile(filepath.Join(dir, "left.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(got), "\n"); n != 63 {
		t.Errorf("left.csv has %d lines, want 63", n)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-x"}, {"word"}, {"-n", "0"}, {"-changes", "0"}, {"-corner", "1"}, {"-slow", "0"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
