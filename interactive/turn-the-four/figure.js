/* S14, chapter 12: a piece of each of the four structures without its name. x is to the right, y is up, and z comes toward the
   reader. All pieces are cells with the edge 1 and their middle at zero. The still twin is figs/S14/s14-12-four-structures.py. */
chbFigure("turn-the-four", (function () {
  var S = chbSpace, W = 420, H = 300, PLUS = "#BE123C", MINUS = "#1D4ED8", METAL = "#C08457", DARK = "#4B5563";
  var FACES = [[0, 0, 0], [0.5, 0.5, 0], [0, 0.5, 0.5], [0.5, 0, 0.5]], TURNS = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]];

  function dist(a, b) { return Math.sqrt((a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1]) + (a[2] - b[2]) * (a[2] - b[2])); }
  function cell(sites) {                              // all sites of one cell, with those on its faces, edges and corners
    var out = [];
    sites.forEach(function (s, kind) {
      for (var i = -1; i < 2; i++) for (var j = -1; j < 2; j++) for (var k = -1; k < 2; k++) {
        var p = [s[0] + i, s[1] + j, s[2] + k];
        if (p.every(function (x) { return x > -1e-9 && x < 1 + 1e-9; })) out.push({ p: p.map(function (x) { return x - 0.5; }), kind: kind });
      }
    });
    return out;
  }

  function metal() { return { atoms: cell(FACES).map(function (a) { return { p: a.p, r: 0.24, fill: METAL }; }), sticks: [], units: 14 }; }

  function molecules() {
    var atoms = [], sticks = [], d = 116 / 562 / Math.sqrt(3), units = 0;
    cell(FACES).forEach(function (a) {
      var n = atoms.length;
      units += 1;
      atoms.push({ p: a.p, r: 0.075, fill: DARK });
      [-1, 1].forEach(function (s) {
        atoms.push({ p: a.p.map(function (x, i) { return x + s * d * TURNS[a.kind][i]; }), r: 0.075, fill: PLUS });
        sticks.push([n, atoms.length - 1]);
      });
    });
    return { atoms: atoms, sticks: sticks, units: units };
  }

  function net() {
    var at = cell(FACES.concat(FACES.map(function (s) { return s.map(function (x) { return x + 0.25; }); }))), near = Math.sqrt(3) / 4, sticks = [], used = {}, atoms = [];
    at.forEach(function (a, i) {
      for (var j = 0; j < i; j++) if (Math.abs(dist(a.p, at[j].p) - near) < 1e-6) { sticks.push([i, j]); used[i] = used[j] = true; }
    });
    at.forEach(function (a, i) { if (used[i]) { used[i] = atoms.length; atoms.push({ p: a.p, r: 0.07, fill: DARK }); } });
    return { atoms: atoms, sticks: sticks.map(function (s) { return [used[s[0]], used[s[1]]]; }), units: atoms.length };
  }

  function salt() {
    var atoms = [];
    for (var i = -1; i < 2; i++) for (var j = -1; j < 2; j++) for (var k = -1; k < 2; k++) {
      var odd = (i + j + k + 3) % 2;
      atoms.push({ p: [i / 2, j / 2, k / 2], r: odd ? 0.17 : 0.25, fill: odd ? PLUS : MINUS });
    }
    return { atoms: atoms, sticks: [], units: 27 };
  }

  var LIST = [{ say: "metal", net: metal() }, { say: "molecules", net: molecules() }, { say: "giant", net: net() }, { say: "ions", net: salt() }];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var one = LIST[v.n - 1];
      return { net: one.net, balls: one.net.atoms.length, sticks: one.net.sticks.length, say: v.show ? one.say : "hidden" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 150 }, parts = [], f = t.f2;
      m.net.atoms.forEach(function (a) {
        var q = S.place(a.p, o);
        parts.push({ z: q.z, svg: '<circle cx="' + f(q.x) + '" cy="' + f(q.y) + '" r="' + f(a.r * o.scale * q.f) + '" fill="' + a.fill + '" stroke="#fff" stroke-width="0.8"/>' });
      });
      m.net.sticks.forEach(function (s) {                 // two halves, so that a stick goes behind one ball and in front of another
        var a = m.net.atoms[s[0]].p, b = m.net.atoms[s[1]].p, mid = a.map(function (x, i) { return (x + b[i]) / 2; });
        [[a, mid], [mid, b]].forEach(function (h) {
          var p = S.place(h[0], o), q = S.place(h[1], o);
          parts.push({ z: (p.z + q.z) / 2 - 1e-3, svg: '<line class="stick" x1="' + f(p.x) + '" y1="' + f(p.y) + '" x2="' + f(q.x) + '" y2="' + f(q.y) + '"/>' });
        });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
