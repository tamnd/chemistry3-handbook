package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestRun(t *testing.T) {
	var b bytes.Buffer
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	for _, want := range []string{"yield in %", "it is no recipe"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("no %q in\n%s", want, b.String())
		}
	}
}

func TestOut(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-rounds", "5", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	got, err := os.ReadFile(filepath.Join(dir, "rounds.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(string(got), "round,product_g,yield_percent,dirt_mg,dirt_percent\n0,1.9") {
		t.Errorf("rounds.csv begins with\n%s", got)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{"-x"}, {"word"}, {"-solid", "gold"}, {"-mass", "0"}, {"-dirt", "2"}, {"-water", "3"},
		{"-water", "20"}, {"-cold", "101"}, {"-hot", "-1"}, {"-fits", "-1"}, {"-rounds", "0"}, {"-washes", "-1"}, {"-mass", "NaN"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
