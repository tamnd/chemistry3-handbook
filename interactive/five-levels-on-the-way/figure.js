/* F7, chapter 12: the five d levels while two ligands go away or come nearer; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("five-levels-on-the-way", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  var WORD = { xx: "<tspan font-style='italic'>x² − y²</tspan>", zz: "<tspan font-style='italic'>z²</tspan>", xy: "<tspan font-style='italic'>xy</tspan>", xz: "<tspan font-style='italic'>xz, yz</tspan>" }, TINT = { xx: "#B45309", zz: "#B45309", xy: "#1D4ED8", xz: "#1D4ED8" };
  function levels(v) { return { xx: 3, zz: 1 + 2 * v.w, xy: 4 * v.side, xz: (2 + 2 * v.w) * v.side }; }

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
  function note(x, y, text, t, fill) { return { z: 95, svg: '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle"' + (fill ? ' style="fill:' + fill + '"' : "") + ">" + text + "</text>" }; }
  function ball(p, r, o, t, pale) {                             // a ligand
    return ring(p, r, o, t, pale ? 'fill="#FBF3DD" stroke="#D6B878" stroke-width="1.2"' : 'fill="#F3C97A" stroke="#A16207" stroke-width="1.5"');
  }
  function core(p, o, t) { var a = ring(p, 0.15, o, t, 'fill="#94A3B8" stroke="#1F2937" stroke-width="1.5"'); a.z += 0.1; return a; }  // the metal
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = levels(v);
      a.say = v.w === 1 ? "regular" : v.w < 1 ? "away" : "near";
      return a;
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 95, cy: 145, scale: 50 }, a = levels(v), far = 1.4 - 0.4 * v.w, pieces = [core([0, 0, 0], o, t)];
      function y(e) { return 262 - 58 * e; }
      PLACES.forEach(function (p) {
        var q = p[1] ? [0, far * p[1], 0] : p;
        if (p[1] && !v.w) return;
        pieces.push(ball(q, 0.18, o, t, p[1] && v.w < 1));
        pieces = pieces.concat(seg([0, 0, 0], q, o, t, 'stroke="#94A3B8" stroke-width="' + t.f2(p[1] ? 0.6 + 2 * v.w : 2.6) + '"').map(function (x) { x.z -= 0.35; return x; }));
      });
      [0, 1, 2, 3, 4].forEach(function (e) {
        pieces.push({ z: -60, svg: '<path d="M218 ' + t.f2(y(e)) + 'L392 ' + t.f2(y(e)) + '" stroke="#E2E8F0" stroke-width="1"/>' }, note(208, y(e) + 5, String(e), t));
      });
      ["xx", "zz", "xy", "xz"].forEach(function (k) {
        var x = k === "xx" || k === "xy" ? 228 : 312, h = y(a[k]);
        pieces.push({ z: 50, svg: '<path d="' + (k === "xz" ? "M312 " + t.f2(h) + "L345 " + t.f2(h) + "M350 " + t.f2(h) + "L383 " + t.f2(h) : "M" + x + " " + t.f2(h) + "L" + (x + 71) + " " + t.f2(h)) + '" stroke="' + TINT[k] + '" stroke-width="3.4"/>' });
        pieces.push(note(x + 35, h - 7, WORD[k], t));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
