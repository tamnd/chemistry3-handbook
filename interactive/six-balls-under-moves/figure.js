/* F7, chapter 11: the six balls of an octahedron after one move of each of the ten kinds; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("six-balls-under-moves", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", GREEN = "#0D9488";
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  var MOVE = [
    [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    [[0, 0, 1], [1, 0, 0], [0, 1, 0]],
    [[0, 1, 0], [1, 0, 0], [0, 0, -1]],
    [[0, 0, 1], [0, 1, 0], [-1, 0, 0]],
    [[-1, 0, 0], [0, 1, 0], [0, 0, -1]],
    [[-1, 0, 0], [0, -1, 0], [0, 0, -1]],
    [[0, -1, 0], [0, 0, -1], [-1, 0, 0]],
    [[0, 0, 1], [0, 1, 0], [1, 0, 0]],
    [[0, 0, 1], [0, -1, 0], [-1, 0, 0]],
    [[1, 0, 0], [0, -1, 0], [0, 0, 1]]];
  var AXIS = [[0, 1, 0], [0.5774, 0.5774, 0.5774], [0.7071, 0.7071, 0], [0, 1, 0], [0, 1, 0], [0, 1, 0], [0.5774, 0.5774, 0.5774], [-0.7071, 0, 0.7071], [0, 1, 0], [0, 1, 0]],
    SIGN = [0, 3, 2, 4, 2, 0, 6, 0, 4, 0], OPEN = [0, 0, 0, 0, 0, 0, 1, 0, 1, 0], PLANE = [0, 0, 0, 0, 0, 0, 0, 1, 0, 1];
  var NAME = ["<tspan font-style='italic'>E</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>3</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>2</tspan><tspan dy='-9' font-size='11'>′</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>4</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>2</tspan>", "<tspan font-style='italic'>i</tspan>", "<tspan font-style='italic'>S</tspan><tspan dy='4' font-size='11'>6</tspan>", "<tspan font-style='italic'>σ</tspan><tspan dy='4' font-size='11'>d</tspan>", "<tspan font-style='italic'>S</tspan><tspan dy='4' font-size='11'>4</tspan>", "<tspan font-style='italic'>σ</tspan><tspan dy='4' font-size='11'>h</tspan>"];
  function by(k, p) { return MOVE[k].map(function (r) { return r[0] * p[0] + r[1] * p[1] + r[2] * p[2]; }); }
  function stays(k, p) { var q = by(k, p); return Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]) < 0.01; }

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
  var FILL = { "1": "#1D4ED8", "-1": "#CBD5E1" }, EDGE = { "1": "#1E3A8A", "-1": "#64748B" }, MARK = { "1": "#FFFFFF", "-1": "#1F2937" };
  function skin(s) { return 'fill="' + FILL[s] + '" fill-opacity="0.86" stroke="' + EDGE[s] + '" stroke-width="1.2"'; }
  function mark(x, y, s, t) {                                   // a plus or a minus as lines
    return '<path d="M' + t.f2(x - 4.5) + " " + t.f2(y) + "L" + t.f2(x + 4.5) + " " + t.f2(y) + (s > 0 ? "M" + t.f2(x) + " " + t.f2(y - 4.5) + "L" + t.f2(x) + " " + t.f2(y + 4.5) : "") + '" stroke="' + MARK[s] + '" stroke-width="1.7" fill="none"/>';
  }
  function puff(p, r, s, o, t) {                                // a round cloud; its sign stands higher than the dot of the atom
    var a = S.place(p, o), k = r * o.scale * a.f;
    return { z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(k) + '" ' + skin(s) + "/>" + (k > 9 ? mark(a.x, a.y - 0.5 * k, s, t) : "") };
  }
  function drop(base, way, length, s, wide, o, t) {             // one half of a p cloud: a drop that starts at the atom
    var n = Math.hypot(way[0], way[1], way[2]), r = wide * length, a = S.place(base, o), look = skin(s), svg;
    var b = S.place(base.map(function (x, i) { return x + (length - r) * way[i] / n; }), o), k = r * o.scale * b.f, x = b.x - a.x, y = b.y - a.y, d = Math.hypot(x, y);
    if (d <= 1.02 * k) svg = '<circle cx="' + t.f2(b.x) + '" cy="' + t.f2(b.y) + '" r="' + t.f2(k) + '" ' + look + "/>";
    else {
      var q = (d * d - k * k) / (d * d), h = k * Math.sqrt(d * d - k * k) / (d * d);
      svg = '<path d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(a.x + q * x - h * y) + " " + t.f2(a.y + q * y + h * x) + "A" + t.f2(k) + " " + t.f2(k) + " 0 1 0 " + t.f2(a.x + q * x + h * y) + " " + t.f2(a.y + q * y - h * x) + 'Z" stroke-linejoin="round" ' + look + "/>";
    }
    return { z: b.z, svg: svg + mark(b.x, b.y, s, t) };
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function title(text) { return { z: 99, svg: '<text class="lab" x="14" y="24" style="font-size:15px">' + text + "</text>" }; }
  function ball(p, r, o, t, pale) {                             // a ligand
    return ring(p, r, o, t, pale ? 'fill="#FBF3DD" stroke="#D6B878" stroke-width="1.2"' : 'fill="#F3C97A" stroke="#A16207" stroke-width="1.5"');
  }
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
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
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
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = PLACES.filter(function (p) { return stays(v.kind - 1, p); }).length;
      return { stay: n, say: v.kind === 1 ? "start" : n ? "some" : "none" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 84 }, k = v.kind - 1, w = AXIS[k], pieces = edges(PLACES, o, t).concat(sticks(PLACES, o, t), [title(NAME[k])]), u, d;
      PLACES.forEach(function (p, i) {
        var q = by(k, p);
        pieces.push(ball(q, 0.17, o, t));
        if (stays(k, p)) pieces.push(ring(q, 0.25, o, t, 'fill="none" stroke="#1D4ED8" stroke-width="2.4"'));
        if (i === 0) { d = ring(q, 0.06, o, t, 'fill="#BE123C"'); d.z += 7; pieces.push(d); }
      });
      if (SIGN[k]) pieces = pieces.concat(axis(w, 1.35, SIGN[k], o, t, OPEN[k] === 1, OPEN[k] ? GREEN : BLUE));
      if (PLANE[k]) {
        u = w[1] ? [[1.05, 0, 0], [0, 0, 1.05]] : [[1.05 * w[2], 0, -1.05 * w[0]], [0, 1.05, 0]];
        pieces = pieces.concat(sheet(u[0], u[1], o, t));
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
