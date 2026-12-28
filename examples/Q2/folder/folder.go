// Package folder checks a study that somebody else has to repeat.
package folder

import (
	"bufio"
	"crypto/sha256"
	"fmt"
	"io/fs"
	"maps"
	"slices"
	"strings"
)

// List is the file with one line for each other file: its checksum, two spaces, its name.
const List = "sums.txt"

// region sums
// Sums reads every file of a folder and gives its checksum.
func Sums(dir fs.FS) (map[string]string, error) {
	sums := map[string]string{}
	return sums, fs.WalkDir(dir, ".", func(name string, d fs.DirEntry, err error) error {
		if err != nil || d.IsDir() || name == List {
			return err
		}
		body, err := fs.ReadFile(dir, name)
		sums[name] = fmt.Sprintf("%x", sha256.Sum256(body))
		return err
	})
}

// endregion

// region look
// Look compares the files of a folder with its list and gives one word for each name.
func Look(dir fs.FS) (map[string]string, error) {
	now, err := Sums(dir)
	if err != nil {
		return nil, err
	}
	list, err := fs.ReadFile(dir, List)
	if err != nil {
		return nil, err
	}
	word := map[string]string{}
	for name := range now {
		word[name] = "not in the list"
	}
	for line := range strings.Lines(string(list)) {
		sum, name, _ := strings.Cut(strings.TrimSpace(line), "  ")
		switch now[name] {
		case sum:
			word[name] = "ok"
		case "":
			word[name] = "missing"
		default:
			word[name] = "changed"
		}
	}
	return word, nil
}

// endregion

// region says
// Says gives the first line of the folder that begins with this word, and the name of its file.
func Says(dir fs.FS, word string) (line, name string) {
	sums, _ := Sums(dir)
	for _, name := range slices.Sorted(maps.Keys(sums)) {
		body, _ := fs.ReadFile(dir, name)
		for line := range strings.Lines(string(body)) {
			if strings.HasPrefix(line, word) {
				return strings.TrimSpace(line), name
			}
		}
	}
	return "", ""
}

// endregion

// region warm
// Warm makes the table of the argon study from the raw outputs: the mean of the
// temperature from 5 to 10 ps for each file, and the mean of all files.
func Warm(dir fs.FS) (string, error) {
	names, err := fs.Glob(dir, "raw/*.txt")
	if err != nil || len(names) == 0 {
		return "", fmt.Errorf("no raw output in the folder raw")
	}
	table, all := "file             T/K\n", 0.0
	for _, name := range names {
		body, err := fs.ReadFile(dir, name)
		if err != nil {
			return "", err
		}
		sum, n := 0.0, 0.0
		lines := bufio.NewScanner(strings.NewReader(string(body)))
		for lines.Scan() {
			var ps, pairs, motion, total, kelvin float64
			if k, _ := fmt.Sscan(lines.Text(), &ps, &pairs, &motion, &total, &kelvin); k == 5 && ps >= 5 {
				sum, n = sum+kelvin, n+1
			}
		}
		if n == 0 {
			return "", fmt.Errorf("%s: no line from 5 ps on", name)
		}
		table += fmt.Sprintf("%-14s %5.1f\n", name, sum/n)
		all += sum / n / float64(len(names))
	}
	return table + fmt.Sprintf("%-14s %5.1f\n", "mean", all), nil
}

// endregion
