package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	for folder, formula := range map[string]string{"cl2": "Cl2", "br2": "Br2", "brcl": "BrCl", "chcl3": "CHCl3"} {
		dir := t.TempDir()
		if err := run([]string{"-formula", formula, "-out", dir}, io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"pattern.csv", "summary.json"} {
			got, err := os.ReadFile(filepath.Join(dir, name))
			if err != nil {
				t.Fatal(err)
			}
			want, err := os.ReadFile(filepath.Join("out", folder, name))
			if err != nil {
				t.Fatal(err)
			}
			if !bytes.Equal(got, want) {
				t.Errorf("%s differs from out/%s/%s: run the commands of README.md again", name, folder, name)
			}
		}
	}
}

// With as much of one isotope as of the other, Cl2 has 25, 50 and 25 percent.
func TestMix(t *testing.T) {
	var b strings.Builder
	if err := run([]string{"-mix", "Cl=50,50", "-out", t.TempDir()}, &b); err != nil {
		t.Fatal(err)
	}
	if s := b.String(); strings.Count(s, " 25.00 ") != 2 || strings.Count(s, " 50.00 ") != 1 {
		t.Error(s)
	}
}

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-formula", "Xx2"}, {"-out", dir, "-formula", "cl2"}, {"-out", dir, "-least", "-1"},
		{"-out", dir, "-mix", "Cl=100"}, {"-out", dir, "-mix", "Cl=50,60"}, {"-out", dir, "-mix", "Cl=a,b"}, {"-out", dir, "-mix", "Cl=150,-50"}, {"-out", dir, "-mix", "Q"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
