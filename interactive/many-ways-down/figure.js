/* F7, chapter 12: an octahedron with one, two or three ligands of another kind; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("many-ways-down", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  var SET = [[1, 0], [2, 1], [2, 0], [3, 0], [3, 1]];           // how many other ligands, and how many opposite pairs among them
  function ways(k) {
    var out = [], i, s, n;
    for (i = 63; i > 0; i--) {
      s = [0, 1, 2, 3, 4, 5].filter(function (j) { return i >> (5 - j) & 1; });
      n = [0, 1, 2].filter(function (j) { return s.indexOf(2 * j) >= 0 && s.indexOf(2 * j + 1) >= 0; }).length;
      if (s.length === SET[k][0] && n === SET[k][1]) out.push(s);
    }
    return out;
  }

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
  function ball(p, r, o, t, pale) {                             // a ligand
    return ring(p, r, o, t, pale ? 'fill="#FBF3DD" stroke="#D6B878" stroke-width="1.2"' : 'fill="#F3C97A" stroke="#A16207" stroke-width="1.5"');
  }
  function core(p, o, t) { var a = ring(p, 0.15, o, t, 'fill="#94A3B8" stroke="#1F2937" stroke-width="1.5"'); a.z += 0.1; return a; }  // the metal
  function other(p, r, o, t) { return ring(p, r, o, t, 'fill="#86EFAC" stroke="#15803D" stroke-width="2"'); }  // a ligand of another kind
  function sticks(places, o, t) {                               // from the metal to the ligands, behind the clouds
    var out = [], c = ring([0, 0, 0], 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
    places.forEach(function (p) { out = out.concat(seg([0, 0, 0], p, o, t, 'stroke="#94A3B8" stroke-width="2.6"')); });
    out.forEach(function (q) { q.z -= 0.35; });
    c.z = 6;
    return out.concat([c]);
  }
  function edges(places, o, t) {                                // the twelve edges of the octahedron
    var out = [];
    places.forEach(function (p, i) {
      places.slice(i + 1).forEach(function (q) { if (Math.abs(p[0] * q[0] + p[1] * q[1] + p[2] * q[2]) < 0.01) out = out.concat(seg(p, q, o, t, 'stroke="#CBD5E1" stroke-width="1.3"')); });
    });
    out.forEach(function (q) { q.z -= 2; });
    return out;
  }
  function letters(r, o, t) {                                   // the names of the axes at their plus ends
    return [["x", [0, 0, r]], ["y", [r, 0, 0]], ["z", [0, r, 0]]].map(function (a) { var w = word(a[1], "<tspan font-style='italic'>" + a[0] + "</tspan>", o, t, a[0] === "x" ? 9 : 0, a[0] === "x" ? 11 : 4); w.z = 90; return w; });
  }
  var ALL = (function () {                                      // the 48 moves of the octahedron: each axis goes to an axis, with a sign
    var out = [];
    [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].forEach(function (a) {
      [1, -1].forEach(function (i) { [1, -1].forEach(function (j) { [1, -1].forEach(function (k) { out.push(function (p) { return [i * p[a[0]], j * p[a[1]], k * p[a[2]]]; }); }); }); });
    });
    return out;
  })();
  function stays(list, f) {                                     // does the move f carry each place [x, y, z, kind] to a place of the same kind?
    return list.every(function (p) {
      var q = f(p);
      return list.some(function (r) { return r[3] === p[3] && Math.hypot(q[0] - r[0], q[1] - r[1], q[2] - r[2]) < 1e-6; });
    });
  }
  function left(list) { return ALL.filter(function (f) { return stays(list, f); }).length; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var w = ways(v.set - 1), s = w[(v.way - 1) % w.length];
      return { left: left(PLACES.map(function (p, i) { return p.concat([s.indexOf(i) < 0 ? 0 : 1]); })), ways: w.length, say: ["one", "opposite", "neighbors", "face", "row"][v.set - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 84 }, w = ways(v.set - 1), s = w[(v.way - 1) % w.length], pieces = edges(PLACES, o, t).concat(sticks(PLACES, o, t), [core([0, 0, 0], o, t)], letters(1.36, o, t));
      PLACES.forEach(function (p, i) { pieces.push(s.indexOf(i) < 0 ? ball(p, 0.18, o, t) : other(p, 0.18, o, t)); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
