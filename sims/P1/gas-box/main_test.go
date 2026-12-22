package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"testing"
)

// The command gives the files of out/ again, so out/ is what this program writes with its default values.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"walls.csv", "sizes.csv", "times.csv", "speeds.csv", "tail.csv", "summary.json"} {
		got, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		want, err := os.ReadFile(filepath.Join("out", name))
		if err != nil {
			t.Fatal(err)
		}
		if !bytes.Equal(got, want) {
			t.Errorf("%s differs from out/%s: run the command of README.md again", name, name)
		}
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{}, {"-out", t.TempDir(), "-ps", "1"}, {"-out", t.TempDir(), "-radius", "9"}, {"-out", t.TempDir(), "-mass", "0"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
