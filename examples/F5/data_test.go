// Package f5 has no program of its own. This test looks after the small data files of the volume.
package f5

import (
	"crypto/sha256"
	"fmt"
	"os"
	"strings"
	"testing"
)

func TestDataFiles(t *testing.T) {
	entries, err := os.ReadDir("data")
	if err != nil {
		t.Fatal(err)
	}
	sums := read(t, "SHA256SUMS")
	licences := read(t, "LICENSES.md")
	files := 0
	for _, entry := range entries {
		name := entry.Name()
		if name == "SHA256SUMS" || name == "LICENSES.md" {
			continue
		}
		files++
		body := read(t, name)
		first, _, _ := strings.Cut(body, "\n")
		word := strings.TrimPrefix(first, "# ")
		if !strings.HasPrefix(word, "invented") && !strings.HasPrefix(word, "computed") {
			t.Errorf("%s: the first line is %q, and it must begin with \"# invented\" or \"# computed\"", name, first)
		}
		if line := fmt.Sprintf("%x  %s\n", sha256.Sum256([]byte(body)), name); !strings.Contains(sums, line) {
			t.Errorf("%s: SHA256SUMS does not have the line %q", name, line)
		}
		if !strings.Contains(licences, "| `"+name+"` |") {
			t.Errorf("%s: no row in LICENSES.md", name)
		}
	}
	if n := strings.Count(sums, "\n"); n != files {
		t.Errorf("SHA256SUMS has %d lines for %d files", n, files)
	}
}

func read(t *testing.T, name string) string {
	t.Helper()
	body, err := os.ReadFile("data/" + name)
	if err != nil {
		t.Fatal(err)
	}
	return string(body)
}
