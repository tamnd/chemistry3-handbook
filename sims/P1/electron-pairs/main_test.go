package main

import (
	"bytes"
	"io"
	"os"
	"path/filepath"
	"strconv"
	"testing"
)

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	cases := map[string][]string{"four-strong": {"-n", "4", "-strong", "1.5"}, "five-strong": {"-n", "5", "-strong", "1.5"}}
	for n, name := range map[int]string{2: "two", 3: "three", 4: "four", 5: "five", 6: "six"} {
		cases[name] = []string{"-n", strconv.Itoa(n)}
	}
	for folder, args := range cases {
		dir := t.TempDir()
		if err := run(append(args, "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"places.csv", "angles.csv", "path.csv", "summary.json"} {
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
	for _, args := range [][]string{{}, {"-out", dir, "-n", "1"}, {"-out", dir, "-n", "101"}, {"-out", dir, "-strong", "0"},
		{"-out", dir, "-strong", "NaN"}, {"-out", dir, "-tries", "0"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
