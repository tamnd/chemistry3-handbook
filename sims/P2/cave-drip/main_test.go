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
	for name, args := range map[string][]string{
		"standard":  nil,
		"cold":      {"-t", "10"},
		"real-ions": {"-activity"},
	} {
		dir := t.TempDir()
		if err := run(append(args, "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, file := range []string{"steps.csv", "calcite.csv", "summary.json"} {
			got, err := os.ReadFile(filepath.Join(dir, file))
			if err != nil {
				t.Fatal(err)
			}
			want, err := os.ReadFile(filepath.Join("out", name, file))
			if err != nil {
				t.Fatal(err)
			}
			if !bytes.Equal(got, want) {
				t.Errorf("%s/%s differs from out/: run the commands of README.md again", name, file)
			}
		}
	}
}

func TestPrint(t *testing.T) {
	for args, want := range map[string]string{
		"":                             "leaves 89.",
		"-below 4.2e-4 -above 0.01":    "each litre takes 89.",
		"-below 4.2e-4 -above 4.2e-4 ": "each litre leaves 0.0 mg",
	} {
		var b bytes.Buffer
		if err := run(strings.Fields(args), &b); err != nil {
			t.Fatal(err)
		}
		if !strings.Contains(b.String(), want) {
			t.Errorf("%s printed %q", args, b.String())
		}
	}
}

func TestFlags(t *testing.T) {
	for _, args := range []string{"-x", "word", "-t -1", "-t 91", "-t NaN", "-below 0", "-above 0", "-magnesium -1", "-salt -1"} {
		if err := run(strings.Fields(args), io.Discard); err == nil {
			t.Errorf("%s: no error", args)
		}
	}
}
