package out

import (
	"os"
	"path/filepath"
	"testing"
)

func TestFiles(t *testing.T) {
	d, err := New(filepath.Join(t.TempDir(), "a", "b"), "go run ./X")
	if err != nil {
		t.Fatal(err)
	}
	if err := d.CSV("t.csv", []string{"t_s", "n"}, [][]float64{{0, 3}, {1.0 / 3, 1e-9}}, 6); err != nil {
		t.Fatal(err)
	}
	if err := d.JSON("s.json", map[string]any{"n": 3}); err != nil {
		t.Fatal(err)
	}
	for name, want := range map[string]string{
		"t.csv":  "# go run ./X\nt_s,n\n0,3\n0.333333,1e-09\n",
		"s.json": "{\n  \"command\": \"go run ./X\",\n  \"n\": 3\n}\n",
	} {
		if got, _ := os.ReadFile(filepath.Join(d.Path, name)); string(got) != want {
			t.Errorf("%s:\n%s\nwant\n%s", name, got, want)
		}
	}
}
