// Package out writes the output of a simulation for the figures: CSV files whose first line is a comment with the
// command, and summary.json.
package out

import (
	"bufio"
	"encoding/json"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

// Dir is an output folder. Command is the command that writes it, as the comment of each file gives it.
type Dir struct {
	Path, Command string
}

// New makes the folder if it does not exist.
func New(path, command string) (*Dir, error) {
	return &Dir{path, command}, os.MkdirAll(path, 0o755)
}

// CSV writes a table: head has the names of the columns with their units, as "t_s", and each row has one number for each
// column. Digits is the number of significant digits. The files have 10 or fewer, so that they are the same on every
// machine.
func (d *Dir) CSV(name string, head []string, rows [][]float64, digits int) error {
	f, err := os.Create(filepath.Join(d.Path, name))
	if err != nil {
		return err
	}
	w := bufio.NewWriter(f)
	w.WriteString("# " + d.Command + "\n" + strings.Join(head, ",") + "\n")
	for _, r := range rows {
		for i, x := range r {
			if i > 0 {
				w.WriteByte(',')
			}
			w.WriteString(strconv.FormatFloat(x, 'g', digits, 64))
		}
		w.WriteByte('\n')
	}
	if err := w.Flush(); err != nil {
		return err
	}
	return f.Close()
}

// JSON writes a value, with the command under the key "command" when v is a map.
func (d *Dir) JSON(name string, v map[string]any) error {
	v["command"] = d.Command
	b, err := json.MarshalIndent(v, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(d.Path, name), append(b, '\n'), 0o644)
}
