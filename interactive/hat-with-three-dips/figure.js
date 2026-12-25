/* F7, chapter 12: the energy over the plane of the two ways to change the form, from above; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("hat-with-three-dips", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  function energy(r, a, b) { return -r + r * r / 2 - b * r * r * Math.cos(3 * a * Math.PI / 180); }
  function form(r, a) {                                         // the steps along z, x and y
    var c = Math.cos(a * Math.PI / 180) / Math.sqrt(6), s = Math.sin(a * Math.PI / 180) / Math.SQRT2;
    return [2 * c, s - c, -c - s].map(function (x) { return 1 + 0.3 * r * x; });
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
  function note(x, y, text, t, fill) { return { z: 95, svg: '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle"' + (fill ? ' style="fill:' + fill + '"' : "") + ">" + text + "</text>" }; }
  function ball(p, r, o, t, pale) {                             // a ligand
    return ring(p, r, o, t, pale ? 'fill="#FBF3DD" stroke="#D6B878" stroke-width="1.2"' : 'fill="#F3C97A" stroke="#A16207" stroke-width="1.5"');
  }
  function core(p, o, t) { var a = ring(p, 0.15, o, t, 'fill="#94A3B8" stroke="#1F2937" stroke-width="1.5"'); a.z += 0.1; return a; }  // the metal
  function sticks(places, o, t) {                               // from the metal to the ligands, behind the clouds
    var out = [], c = ring([0, 0, 0], 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
    places.forEach(function (p) { out = out.concat(seg([0, 0, 0], p, o, t, 'stroke="#94A3B8" stroke-width="2.6"')); });
    out.forEach(function (q) { q.z -= 0.35; });
    c.z = 6;
    return out.concat([c]);
  }
  function letters(r, o, t) {                                   // the names of the axes at their plus ends
    return [["x", [0, 0, r]], ["y", [r, 0, 0]], ["z", [0, r, 0]]].map(function (a) { var w = word(a[1], "<tspan font-style='italic'>" + a[0] + "</tspan>", o, t, a[0] === "x" ? 9 : 0, a[0] === "x" ? 11 : 4); w.z = 90; return w; });
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { energy: Math.round(1e9 * energy(v.r, v.t, v.b)) / 1e9 + 0, say: v.r === 0 ? "peak" : v.b === 0 ? "ring" : v.t % 120 === 0 ? "long" : v.t % 120 === 60 ? "flat" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 82, cy: 145, scale: 35 }, f = form(v.r, v.t), a = PLACES.map(function (p) { return [p[0] * f[2], p[1] * f[0], p[2] * f[1]]; }), R = 56, X = 280, Y = 145;
      var pieces = sticks(a, o, t).concat([core([0, 0, 0], o, t)], a.map(function (x) { return ball(x, 0.18, o, t); }), letters(1.82, o, t)), i, j, q, e, d;
      function at(r, g) { return [X + R * r * Math.cos(g * Math.PI / 180), Y - R * r * Math.sin(g * Math.PI / 180)]; }
      for (i = 0; i < 9; i++) {
        for (j = 0; j < 48; j++) {
          e = Math.min(1, Math.max(0, (energy(0.2 * i + 0.1, 7.5 * j, v.b) + 0.63) / 0.68));
          q = [at(0.2 * i, 7.5 * j - 3.75), at(0.2 * i + 0.2, 7.5 * j - 3.75), at(0.2 * i + 0.2, 7.5 * j + 3.75), at(0.2 * i, 7.5 * j + 3.75)];
          d = "rgb(" + [Math.round(60 + 180 * e), Math.round(105 + 139 * e), Math.round(222 + 31 * e)].join(",") + ")";
          pieces.push({ z: -60, svg: '<path d="M' + q.map(function (c) { return t.f2(c[0]) + " " + t.f2(c[1]); }).join("L") + 'Z" fill="' + d + '" stroke="' + d + '" stroke-width="0.6"/>' });
        }
      }
      ["z", "x", "y"].forEach(function (n, k) { q = at(2.03, 120 * k); pieces.push(note(q[0], q[1] + 5, "<tspan font-style='italic'>" + n + "</tspan>", t)); });
      q = at(v.r, v.t);
      pieces.push({ z: 60, svg: '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="6" fill="#BE123C" stroke="#fff" stroke-width="1.5"/>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
