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
	for folder, args := range map[string][]string{"standard": nil, "more-gas": {"-alkalinity", "2304.7", "-air", "800"}, "pure-water": {"-pure", "-t", "25"}} {
		dir := t.TempDir()
		if err := run(append(slices.Clone(args), "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"air.csv", "shares.csv", "summary.json"} {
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
	for _, args := range [][]string{{}, {"-out", dir, "-air", "400"}, {"-out", dir, "-ph", "8", "-air", "400", "-carbon", "2000"}, {"-out", dir, "-carbon", "0", "-ph", "8"},
		{"-out", dir, "-t", "50"}, {"-out", dir, "-salinity", "5"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
