package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"testing"
)

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	for folder, args := range map[string][]string{"equal": nil, "unequal": {"-a", "10", "-b", "40"}} {
		dir := t.TempDir()
		if err := run(append(args, "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"trace.csv", "places.csv", "histogram.csv", "summary.json"} {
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
	for _, args := range [][]string{{}, {"-out", t.TempDir(), "-a", "0"}, {"-out", t.TempDir(), "-runs", "1"}, {"-out", t.TempDir(), "-qa", "-1"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
