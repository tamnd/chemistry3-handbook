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
		"ethanoic/dilution.csv": {"-acid", "ethanoic:0.10:0:4.76", "-dilute", "1e-9,1,91"},
		"carbonic/shares.csv":   {"-acid", "carbonic:0.0010:0:6.37,10.33", "-shares", "3,13,101"},
	} {
		dir := t.TempDir()
		if err := run(append(args, "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		got, err := os.ReadFile(filepath.Join(dir, filepath.Base(name)))
		if err != nil {
			t.Fatal(err)
		}
		want, err := os.ReadFile(filepath.Join("out", name))
		if err != nil {
			t.Fatal(err)
		}
		if !bytes.Equal(got, want) {
			t.Errorf("%s differs from out/: run the commands of README.md again", name)
		}
	}
}

func TestPrint(t *testing.T) {
	var b bytes.Buffer
	if err := run([]string{"-acid", "ethanoic:0.10:0:4.76"}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.HasPrefix(b.String(), "pH 2.88\n") || !strings.Contains(b.String(), "ethanoic, charge -1") {
		t.Errorf("printed %q", b.String())
	}
}

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{
		{"-x"}, {"word"}, {"-acid", "ethanoic:0.10"}, {"-acid", "a:x:0:4"}, {"-acid", "a:1:0:"}, {"-acid", "a:-1:0:4"},
		{"-shares", "1,2,3"}, {"-out", dir}, {"-acid", "a:1:0:4", "-shares", "2,1,5", "-out", dir},
		{"-acid", "a:1:0:4", "-dilute", "0,1,5", "-out", dir}, {"-acid", "a:1:0:4", "-dilute", "1e-3,1,2.5", "-out", dir},
	} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
