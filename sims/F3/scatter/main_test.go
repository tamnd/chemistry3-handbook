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
	for _, want := range []string{"1000 people take 4 readings", "0.5000", "0.609", "3.18 s/sqrt(N)", "0.950"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
	if strings.Contains(b.String(), "push") {
		t.Errorf("a push without the flag:\n%s", b.String())
	}
}

// The coins of Section 3.6: a bar of s/sqrt(N) holds the true value for 23 of 100 packages only.
func TestCoins(t *testing.T) {
	var b bytes.Buffer
	if err := run([]string{"-n", "250", "-push", "0.21"}, &b); err != nil {
		t.Fatal(err)
	}
	for _, want := range []string{"share a push", "0.2193", "0.227"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
}

func TestPeople(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-n", "10", "-people", "50", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	got, err := os.ReadFile(filepath.Join(dir, "people.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(got), "\n"); n != 52 {
		t.Errorf("people.csv has %d lines, want 52", n)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-x"}, {"word"}, {"-n", "1"}, {"-n", "1001"}, {"-people", "0"}, {"-push", "-1"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
	if err := run([]string{"-people", "1"}, io.Discard); err != nil {
		t.Error(err)
	}
}
