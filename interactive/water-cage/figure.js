/* B1, chapter 2: twenty molecules of water around one methane, to turn. Places in angstroms. See figure.yaml. */
chbFigure("water-cage", (function () {
  var S = chbSpace, W = 440, H = 330, G = (1 + Math.sqrt(5)) / 2, LONG = 2.8 * G / 2, OH = 0.96, GREY = "#6B7280", WARM = "#B45309";
  // the corners of a regular solid with twelve faces of five, 2.8 angstroms from corner to corner
  var tops = [];
  [-1, 1].forEach(function (a) { [-1, 1].forEach(function (b) { [-1, 1].forEach(function (c) { tops.push([a, b, c]); }); }); });
  [-1, 1].forEach(function (a) { [-1, 1].forEach(function (b) { tops.push([0, a / G, b * G], [a / G, b * G, 0], [a * G, 0, b / G]); }); });
  tops = tops.map(function (p) { return p.map(function (x) { return x * LONG; }); });
  // each hydrogen bond, from the molecule that gives the hydrogen to the one that takes it
  var BONDS = [[0, 8], [0, 10], [1, 9], [1, 11], [2, 12], [3, 12], [3, 13], [4, 15], [4, 16], [5, 11], [6, 14], [6, 18], [7, 17], [7, 19], [8, 4],
    [8, 14], [9, 0], [9, 15], [10, 2], [11, 17], [12, 18], [13, 1], [13, 10], [14, 2], [15, 5], [16, 6], [17, 3], [18, 7], [19, 5], [19, 16]];
  var ONE = 7;
  var given = tops.map(function (p, i) { return BONDS.filter(function (b) { return b[0] === i; }).length; });
  function toward(p, q, d) {
    var n = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
    return [0, 1, 2].map(function (k) { return p[k] + (q[k] - p[k]) * d / n; });
  }
  function out(p, d) { return toward(p, [2 * p[0], 2 * p[1], 2 * p[2]], d); }
  var A = 0.6276, methane = { atoms: [["C", 0, 0, 0], ["H", A, A, A], ["H", -A, -A, A], ["H", A, -A, -A], ["H", -A, A, -A]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
  function shown(v) {
    var o = { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 };
    return tops.map(function (p) { return v.show !== 1 || S.place(p, o).z < 1e-8; });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var on = shown(v);
      return { waters: on.filter(Boolean).length, bonds: BONDS.filter(function (b) { return on[b[0]] && on[b[1]]; }).length, say: ["all", "half", "one"][v.show] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 2, scale: 25 }, on = shown(v), parts = S.molecule(methane, o, t.f2);
      function pale(i) { return v.show === 2 && i !== ONE ? 0.28 : 1; }
      function line(p, q, look) {
        var a = S.place(p, o), b = S.place(q, o);
        parts.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
      }
      function ball(p, r, fill, i) {
        var a = S.place(p, o);
        parts.push({ z: a.z + 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(o.scale * a.f * r) + '" fill="' + fill + '" stroke="#1a1a1a" stroke-width="0.8" opacity="' + pale(i) + '"/>' });
      }
      function hydrogen(i, h) {
        line(toward(tops[i], h, 0.34), h, 'stroke="' + GREY + '" stroke-width="3" opacity="' + pale(i) + '"');
        ball(h, 0.2, "#FFFFFF", i);
      }
      // the room of the methane: a ball of 2 angstroms
      var c = S.place([0, 0, 0], o);
      parts.push({ z: -2, svg: '<circle cx="' + t.f2(c.x) + '" cy="' + t.f2(c.y) + '" r="' + t.f2(2 * o.scale) + '" fill="' + WARM + '" fill-opacity="0.22" stroke="' + WARM + '" stroke-width="1"/>' });
      BONDS.forEach(function (b) {
        if (!on[b[0]] || !on[b[1]]) return;
        var mine = v.show !== 2 || b[0] === ONE || b[1] === ONE, h = toward(tops[b[0]], tops[b[1]], OH);
        line(h, toward(tops[b[1]], tops[b[0]], 0.34), 'stroke="#1D6FA5" stroke-width="' + (mine ? 2 : 1) + '" stroke-dasharray="3 3" opacity="' + (mine ? 1 : 0.35) + '"');
      });
      BONDS.forEach(function (b) { if (on[b[0]]) hydrogen(b[0], toward(tops[b[0]], tops[b[1]], OH)); });
      tops.forEach(function (p, i) {
        if (!on[i]) return;
        if (given[i] === 1) hydrogen(i, out(p, OH));
        ball(p, 0.34, "#C30503", i);
      });
      if (v.show === 2) line(out(tops[ONE], given[ONE] === 1 ? 1.2 : 0.4), out(tops[ONE], 1.9), 'stroke="#1D6FA5" stroke-width="2" stroke-dasharray="3 3"');
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
