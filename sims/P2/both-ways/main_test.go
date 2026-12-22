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
	for folder, args := range map[string][]string{"from-a": nil, "from-b": {"-start", "1"}} {
		dir := t.TempDir()
		if err := run(append(args, "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"run.csv", "changes-100.csv", "changes-10000.csv", "summary.json"} {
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
	for _, args := range [][]string{{}, {"-out", dir, "-n", "0"}, {"-out", dir, "-n", "10,x"}, {"-out", dir, "-kf", "-1"}, {"-out", dir, "-kf", "0", "-kb", "0"},
		{"-out", dir, "-start", "2"}, {"-out", dir, "-end", "0"}, {"-out", dir, "-runs", "1"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
	if err := run([]string{"-n", "10", "-kb", "0", "-runs", "2", "-out", dir}, io.Discard); err != nil {
		t.Error("one direction only:", err)
	}
}
