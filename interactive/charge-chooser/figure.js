/* P1, chapter 10: three atoms in a row share four pairs. The reader chooses how many of them lie on the left side; the lone
   pairs and the formal charges follow. */
chbFigure("charge-chooser", (function () {
  var W = 400, H = 220, OUTER = { C: 4, N: 5, O: 6, S: 6 }, PLUS = "#B3471B", MINUS = "#1D4ED8";
  // atoms, and the end that pulls electrons more strongly: 0 left, 2 right, null when the two are the same element
  var P = [[["S", "C", "N"], 2], [["O", "C", "N"], 0], [["N", "N", "O"], 2], [["O", "C", "O"], null]];

  function charges(atoms, a) {                      // v - l - b; an end atom with n shared pairs has 8 - 2n lone electrons
    return [OUTER[atoms[0]] - (8 - 2 * a) - a, OUTER[atoms[1]] - 4, OUTER[atoms[2]] - (8 - 2 * (4 - a)) - (4 - a)];
  }
  function size(q) { return Math.abs(q[0]) + Math.abs(q[1]) + Math.abs(q[2]); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = P[v.particle - 1], q = charges(p[0], v.left), least = Math.min.apply(null, [1, 2, 3].map(function (a) { return size(charges(p[0], a)); }));
      var say = size(q) > least ? "out" : least === 0 ? "zero" : q[p[1]] < 0 ? "best" : "good";
      return { q1: q[0], q2: q[1], q3: q[2], sum: q[0] + q[1] + q[2], say: say };
    },
    draw: function (v, m, t) {
      var atoms = P[v.particle - 1][0], q = [m.q1, m.q2, m.q3], pairs = [v.left, 4 - v.left], X = [90, 200, 310], Y = 75, BASE = 160, UNIT = 22;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, off, dirs, w;
      for (i = 0; i < 2; i++) {
        for (k = 0; k < pairs[i]; k++) {
          off = 7 * (k - (pairs[i] - 1) / 2);
          out += '<line class="line" x1="' + (X[i] + 18) + '" x2="' + (X[i + 1] - 18) + '" y1="' + t.f2(Y + off) + '" y2="' + t.f2(Y + off) + '"/>';
        }
      }
      for (i = 0; i < 3; i++) {
        out += '<text class="lab" style="font-size:22px" x="' + X[i] + '" y="' + (Y + 8) + '" text-anchor="middle">' + atoms[i] + "</text>";
        if (i !== 1) {
          dirs = [[], [i ? 0 : 180], [90, 270], [90, 270, i ? 0 : 180]][4 - pairs[i ? 1 : 0]];
          for (k = 0; k < dirs.length; k++) {
            w = dirs[k] * Math.PI / 180;
            [-4, 4].forEach(function (s) {
              out += '<circle class="dot" r="2.4" cx="' + t.f2(X[i] + 19 * Math.cos(w) - s * Math.sin(w)) + '" cy="' + t.f2(Y + 19 * Math.sin(w) + s * Math.cos(w)) + '"/>';
            });
          }
        }
        // the charge of each atom as a bar on a line for zero
        if (q[i]) {
          out += '<rect x="' + (X[i] - 13) + '" y="' + (q[i] > 0 ? BASE - UNIT * q[i] : BASE) + '" width="26" height="' + UNIT * Math.abs(q[i]) + '" fill="' + (q[i] > 0 ? PLUS : MINUS) + '" fill-opacity="0.75"/>';
        }
        out += '<text class="lab" x="' + (X[i] + 20) + '" y="' + t.f2(BASE + (q[i] < 0 ? 14 : -6)) + '">' + (q[i] > 0 ? "+" + q[i] : q[i] < 0 ? "−" + -q[i] : "0") + "</text>";
      }
      return out + '<line class="axis" x1="50" x2="360" y1="' + BASE + '" y2="' + BASE + '"/>';
    }
  };
})());
