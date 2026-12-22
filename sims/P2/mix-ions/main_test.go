package main

import (
	"bytes"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestCommand(t *testing.T) {
	var b bytes.Buffer
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "solid CaCO3: 0.2502 g, limited by CO3^2-") {
		t.Error(b.String())
	}
	b.Reset()
	if err := run([]string{"-ksp", "1"}, &b); err != nil || !strings.Contains(b.String(), "no solid") {
		t.Error(b.String(), err)
	}
	for _, bad := range [][]string{{"-a", "XY"}, {"-no-such-flag"}} {
		if err := run(bad, &b); err == nil {
			t.Errorf("%v gives no error", bad)
		}
	}
}

// The files in out/ are what the program writes now.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := write(dir); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"mixtures.json", "split.csv"} {
		got, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		want, err := os.ReadFile(filepath.Join("out", name))
		if err != nil {
			t.Fatal(err)
		}
		if !bytes.Equal(got, want) {
			t.Error("out/" + name + " is old: run the command of README.md again")
		}
	}
}
