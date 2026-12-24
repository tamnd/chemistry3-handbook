/* F7, chapter 4: ammonia with one marked hydrogen atom, and two moves that you choose and do one after the other; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("ammonia-two-moves", (function () {
  var S = chbSpace, W = 400, H = 290, R = 0.9377, Y = -0.3816, BLUE = "#1D4ED8";
  var MOVE = [[0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1], [2, 1, 0], [1, 0, 2]];                       // place k goes to place MOVE[n][k]
  var NAME = ["E", "C\u2083", "C\u2083\u00b2", "\u03c3\u2081", "\u03c3\u2082", "\u03c3\u2083"];

  function at(a, r, y) { return [r * Math.cos(a * Math.PI / 180), y, -r * Math.sin(a * Math.PI / 180)]; }
  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function sheet(u, w, o, t) {                                  // a mirror through the middle: a square in small pieces that one can see through
    var out = [], i, j, m = 8;
    function at(a, b) { return S.place([0, 1, 2].map(function (k) { return (2 * a / m - 1) * u[k] + (2 * b / m - 1) * w[k]; }), o); }
    for (i = 0; i < m; i++) {
      for (j = 0; j < m; j++) {
        var c = [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)];
        out.push({ z: (c[0].z + c[2].z) / 2, svg: '<path fill="#B45309" fill-opacity="0.22" d="M' + c.map(function (q) { return t.f2(q.x) + " " + t.f2(q.y); }).join("L") + 'Z"/>' });
      }
    }
    return out;
  }
  function product(q, r) {                                      // the number of the move that does r and then q
    var p = MOVE[r - 1].map(function (k) { return MOVE[q - 1][k]; }).join();
    return MOVE.map(function (m) { return m.join(); }).indexOf(p) + 1;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var whole = product(v.then, v.first), other = product(v.first, v.then), k = v.step > 0 ? MOVE[v.first - 1][0] : 0;
      if (v.step > 1) k = MOVE[v.then - 1][k];
      return { mark: k + 1, whole: whole, other: other, say: v.step === 0 ? "start" : v.step === 1 ? "one" : whole === other ? "same" : "counts" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 138, scale: 84 }, H3 = [0, 120, 240].map(function (a) { return at(a, R, Y); });
      var mol = { atoms: [["N", 0, 0, 0]].concat(H3.map(function (p) { return ["H"].concat(p); })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] };
      var pieces = S.molecule(mol, o, t.f2), next = [v.first, v.then, 1][v.step], e;
      if (next > 3) {
        e = at(120 * (next - 4), 1.2, 0);
        pieces = pieces.concat(sheet(e, [0, 1, 0], o, t));
      } else if (next > 1) pieces = pieces.concat(seg([0, -1, 0], [0, 1.2, 0], o, t, 'stroke="' + BLUE + '" stroke-width="2"'), [sign([0, 1.27, 0], 3, o, t, false, BLUE)]);
      pieces.push(ring(H3[m.mark - 1], 0.36, o, t, 'fill="none" stroke="#BE123C" stroke-width="2.6"'));
      pieces[pieces.length - 1].z += 0.5;
      [0, 1, 2].forEach(function (k) { pieces.push(word(at(120 * k, 1.5, Y), String(k + 1), o, t, 0, 5)); });
      var line = [NAME[v.first - 1], NAME[v.then - 1]].map(function (n, i) { return (v.step === i + 1 ? "[" + n + "]" : n); }).join(" \u2192 ");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="200" y="278" text-anchor="middle">' + line +
        (v.step > 1 ? "\u2003\u2003" + NAME[v.then - 1] + " " + NAME[v.first - 1] + " = " + NAME[m.whole - 1] : "") + "</text>";
    },
  };
})());
