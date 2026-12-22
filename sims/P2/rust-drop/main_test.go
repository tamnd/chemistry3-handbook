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
	for folder, args := range map[string][]string{"standard": nil, "tap-water": {"-salt", "0.003"}, "large": {"-radius", "8", "-height", "2"}} {
		dir := t.TempDir()
		if err := run(append(slices.Clone(args), "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"time.csv", "metal.csv", "oxygen.csv", "summary.json"} {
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
	for _, args := range [][]string{{}, {"-out", dir, "-radius", "0"}, {"-out", dir, "-height", "9"}, {"-out", dir, "-shape", "cube"}, {"-out", dir, "-oxygen", "0"},
		{"-out", dir, "-salt", "0"}, {"-out", dir, "-film", "2"}, {"-out", dir, "-hours", "0"}, {"-out", dir, "-rings", "1"}, {"-out", dir, "-layers", "0"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
