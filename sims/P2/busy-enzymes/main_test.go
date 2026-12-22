package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"slices"
	"testing"
)

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	for folder, args := range map[string][]string{"standard": nil, "one-enzyme": {"-enzymes", "1"}, "loose": {"-off", "9"}} {
		dir := t.TempDir()
		if err := run(append(slices.Clone(args), "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"run.csv", "rate.csv", "both-ways.csv", "summary.json"} {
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

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-enzymes", "0"}, {"-out", dir, "-substrate", "0"}, {"-out", dir, "-on", "0"}, {"-out", dir, "-off", "-1"},
		{"-out", dir, "-cat", "0"}, {"-out", dir, "-end", "0"}, {"-out", dir, "-k", "0"}, {"-out", dir, "-alone", "0"}, {"-out", dir, "-runs", "1"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
