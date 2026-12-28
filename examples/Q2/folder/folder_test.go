package folder

import (
	"io/fs"
	"os"
	"strings"
	"testing"
	"testing/fstest"
)

func TestGoodAndBroken(t *testing.T) {
	for _, c := range []struct {
		folder, file, want string
	}{
		{"good", "raw/seed-1.txt", "ok"},
		{"good", "versions.txt", "ok"},
		{"broken", "raw/seed-1.txt", "changed"},
		{"broken", "raw/seed-2.txt", "ok"},
		{"broken", "raw/seed-4.txt", "not in the list"},
		{"broken", "versions.txt", "missing"},
	} {
		word, err := Look(os.DirFS("testdata/" + c.folder))
		if err != nil {
			t.Fatal(err)
		}
		if word[c.file] != c.want {
			t.Errorf("%s/%s: found %q, wanted %q", c.folder, c.file, word[c.file], c.want)
		}
	}
	good, _ := Look(os.DirFS("testdata/good"))
	for name, word := range good {
		if word != "ok" {
			t.Errorf("the good folder has %s: %s", name, word)
		}
	}
}

func TestSays(t *testing.T) {
	if line, name := Says(os.DirFS("testdata/good"), "seed"); line != "seed      1 2 3" || name != "input.txt" {
		t.Errorf("found %q in %q", line, name)
	}
	if line, _ := Says(os.DirFS("testdata/broken"), "seed"); line != "" {
		t.Errorf("the broken folder has no seed, but found %q", line)
	}
}

func TestWarmIsTheTable(t *testing.T) {
	dir := os.DirFS("testdata/good")
	table, err := Warm(dir)
	if err != nil {
		t.Fatal(err)
	}
	old, err := fs.ReadFile(dir, "table.txt")
	if err != nil || table != string(old) {
		t.Errorf("made again:\n%s\nin the folder:\n%s", table, old)
	}
	if !strings.HasSuffix(table, "206.6\n") {
		t.Errorf("the mean is not 206.6 K:\n%s", table)
	}
}

func TestOneLetter(t *testing.T) {
	a, _ := Sums(fstest.MapFS{"a.txt": {Data: []byte("213")}})
	b, _ := Sums(fstest.MapFS{"a.txt": {Data: []byte("231")}})
	if len(a["a.txt"]) != 64 || a["a.txt"] == b["a.txt"] {
		t.Error("two texts have one sum")
	}
}

func TestNoList(t *testing.T) {
	if _, err := Look(fstest.MapFS{"a.txt": {Data: []byte("1")}}); err == nil {
		t.Error("a folder without a list has passed")
	}
}

// TestFiveWays breaks the good folder in the five ways of the figure break-it-on-purpose.
func TestFiveWays(t *testing.T) {
	const raw, input, table = "raw/seed-1.txt", "input.txt", "table.txt"
	wrong := func(body []byte) []byte {
		return []byte(strings.Replace(string(body), "284.8    -64.3  213", "284.8    -64.3  231", 1))
	}
	newList := func(m fstest.MapFS) {
		sums, _ := Sums(m)
		list := ""
		for name, sum := range sums {
			list += sum + "  " + name + "\n"
		}
		m[List] = &fstest.MapFile{Data: []byte(list)}
	}
	for way, c := range []struct {
		hurt  func(m fstest.MapFS)
		holes int
	}{
		{func(m fstest.MapFS) {}, 0},
		{func(m fstest.MapFS) { m[raw].Data = wrong(m[raw].Data) }, 2},
		{func(m fstest.MapFS) { delete(m, "versions.txt") }, 2},
		{func(m fstest.MapFS) {
			m[input].Data = []byte(strings.Replace(string(m[input].Data), "seed      1 2 3\n", "", 1))
			newList(m)
		}, 1},
		{func(m fstest.MapFS) {
			m[raw].Data = wrong(m[raw].Data)
			again, _ := Warm(m)
			m[table].Data = []byte(again)
			newList(m)
		}, 0},
	} {
		m := fstest.MapFS{}
		good := os.DirFS("testdata/good")
		_ = fs.WalkDir(good, ".", func(name string, d fs.DirEntry, _ error) error {
			if !d.IsDir() {
				body, _ := fs.ReadFile(good, name)
				m[name] = &fstest.MapFile{Data: body}
			}
			return nil
		})
		c.hurt(m)
		holes := 0
		words, _ := Look(m)
		for _, w := range words {
			if w != "ok" {
				holes++
			}
		}
		for _, w := range []string{"seed", "version"} {
			if _, name := Says(m, w); name == "" {
				holes++
			}
		}
		if again, _ := Warm(m); again != string(m[table].Data) {
			holes++
		}
		if holes != c.holes {
			t.Errorf("way %d: %d holes, wanted %d", way, holes, c.holes)
		}
	}
}
