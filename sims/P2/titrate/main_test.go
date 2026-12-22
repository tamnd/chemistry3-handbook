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
		"ethanoic":   nil,
		"dilute":     {"-dilute", "100"},
		"phosphoric": {"-acid", "phosphoric:0.10:0:2.15,7.21,12.34", "-to", "80", "-points", "801"},
	} {
		dir := t.TempDir()
		if err := run(append(args, "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, file := range []string{"curve.csv", "capacity.csv", "summary.json"} {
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
	for _, c := range []struct {
		args string
		want string
	}{
		{"", " 10.00 mL: 0.5 protons gone from each molecule of ethanoic, pH 4.76\n"},
		{"-acid ammonia:0.10:1:9.25 -base -0.10", "at the start pH 11.12"},
		{"-water -base -1 -volume 100 -to 1", "at the start pH 7.00"},
		{"-weak ammonia:0.10:1:9.25 -indicator 13", "the flask never comes to pH 13.00"},
	} {
		var b bytes.Buffer
		if err := run(strings.Fields(c.args), &b); err != nil {
			t.Fatal(err)
		}
		if !strings.Contains(b.String(), c.want) {
			t.Errorf("%s printed %q", c.args, b.String())
		}
	}
}

func TestFlags(t *testing.T) {
	for _, args := range []string{
		"-x", "word", "-acid a:1", "-acid a:x:0:4", "-acid a:1:0:x", "-acid a:-1:0:4", "-weak a:1", "-to 0", "-points 1",
		"-dilute 0", "-volume 0", "-water -acid a:1:0:4",
	} {
		if err := run(strings.Fields(args), io.Discard); err == nil {
			t.Errorf("%s: no error", args)
		}
	}
}
