/* F4, chapter 12: a SMILES line read sign by sign. The bonds come from the line; only the places of the atoms on the paper are given,
   in units of one bond with y up, from RDKit 2026.09.3. */
chbFigure("line-to-drawing", (function () {
  var W = 510, H = 262;
  var LINES = [
    ["acetic acid", "CC(=O)O", 78, [[-0.87, -0.5], [0, 0], [0, 1], [0.87, -0.5]]],
    ["limonene", "CC1=CCC(CC1)C(=C)C", 40, [[-2.17, 1.25], [-1.3, 0.75], [-0.43, 1.25], [0.43, 0.75], [0.43, -0.25], [-0.43, -0.75], [-1.3, -0.25], [1.3, -0.75], [2.17, -0.25], [1.3, -1.75]]],
    ["caffeine", "CN1C=NC2=C1C(=O)N(C(=O)N2C)C", 36, []],
  ];
  LINES[2][3] = [[1.79, -1.634], [1.481, -0.683], [2.069, 0.126], [1.481, 0.935], [0.53, 0.626], [0.53, -0.374], [-0.336, -0.874], [-0.336, -1.874],
    [-1.202, -0.374], [-1.202, 0.626], [-2.068, 1.126], [-0.336, 1.126], [-0.336, 2.126], [-2.068, -0.874]];

  function run(v) {
    var s = LINES[v.line - 1][1], n = Math.min(v.read, s.length), ends = {}, here = -1, order = 1, bonds = [], atoms = [], cuts = {}, stack = [], say = "first", i, c;
    for (i = 0; i < n; i++) {
      c = s[i];
      if (c === "=") { order = 2; say = "bond"; }
      else if (c === "(") { stack.push(here); say = "leave"; }
      else if (c === ")") { here = stack.pop(); say = "back"; }
      else if (/\d/.test(c)) {
        ends[c] = here;
        if (c in cuts) { bonds.push([cuts[c], here, 1]); delete cuts[c]; say = "close"; } else { cuts[c] = here; say = "open"; }
      } else { if (here >= 0) { bonds.push([here, atoms.length, order]); say = "atom"; } here = atoms.length; atoms.push(c); order = 1; }
    }
    return { n: n, here: here, bonds: bonds, atoms: atoms, cuts: cuts, ends: ends, stack: stack, say: v.read >= s.length ? "done" : say };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var r = run(v); return { atoms: r.atoms.length, cuts: Object.keys(r.cuts).length, trips: r.stack.length, say: r.say }; },
    draw: function (v, m, t) {
      var L = LINES[v.line - 1], r = run(v), whole = run({ line: v.line, read: 99 }), s = L[1], step = 15.5, x0 = 255 - step * (s.length - 1) / 2, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i;
      out += '<rect class="fill-soft" x="' + t.f2(x0 + step * (r.n - 1) - 8.5) + '" y="12" width="17" height="24" rx="4"/>';
      for (i = 0; i < s.length; i++) out += '<text style="font-size:18px;font-family:ui-monospace,Menlo,Consolas,monospace" fill="currentColor"' + (i < r.n ? "" : ' opacity="0.3"') + ' x="' + t.f2(x0 + step * i) + '" y="30" text-anchor="middle">' + s[i] + "</text>";
      out += '<text class="num" x="20" y="250">' + L[0] + "</text>";
      var ys = L[3].map(function (p) { return p[1]; }), xs = L[3].map(function (p) { return p[0]; }), k = L[2];
      var my = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2, mx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2;
      var P = L[3].map(function (p) { return [255 + k * (p[0] - mx), 146 - k * (p[1] - my)]; });
      for (i = r.atoms.length; i < P.length; i++) out += '<circle class="fill-grid" cx="' + t.f2(P[i][0]) + '" cy="' + t.f2(P[i][1]) + '" r="3"/>';
      r.bonds.forEach(function (b) {
        var p = P[b[0]], q = P[b[1]], l = Math.hypot(q[0] - p[0], q[1] - p[1]), n = [-(q[1] - p[1]) / l, (q[0] - p[0]) / l];
        (b[2] === 2 ? [-2.4, 2.4] : [0]).forEach(function (o) {
          out += '<line stroke="currentColor" stroke-width="1.7" x1="' + t.f2(p[0] + o * n[0]) + '" y1="' + t.f2(p[1] + o * n[1]) + '" x2="' + t.f2(q[0] + o * n[0]) + '" y2="' + t.f2(q[1] + o * n[1]) + '"/>';
        });
      });
      r.stack.forEach(function (a, j) { out += '<circle class="line" style="stroke-dasharray:3 3" cx="' + t.f2(P[a][0]) + '" cy="' + t.f2(P[a][1]) + '" r="' + (15 + 3 * j) + '"/>'; });
      if (r.say !== "done") out += '<circle class="fill-a" cx="' + t.f2(P[r.here][0]) + '" cy="' + t.f2(P[r.here][1]) + '" r="12.5"/>';
      r.atoms.forEach(function (a, j) {
        out += '<circle class="body" cx="' + t.f2(P[j][0]) + '" cy="' + t.f2(P[j][1]) + '" r="10"/><text class="lab" style="stroke:none" x="' + t.f2(P[j][0]) + '" y="' + t.f2(P[j][1] + 4) + '" text-anchor="middle">' + a + "</text>";
      });
      Object.keys(r.cuts).forEach(function (c) {
        var p = P[r.cuts[c]], q = P[whole.ends[c]], l = Math.hypot(q[0] - p[0], q[1] - p[1]), d = [(q[0] - p[0]) / l, (q[1] - p[1]) / l];
        out += '<line class="line" style="stroke-dasharray:3 2" x1="' + t.f2(p[0] + 10 * d[0]) + '" y1="' + t.f2(p[1] + 10 * d[1]) + '" x2="' + t.f2(p[0] + 21 * d[0]) + '" y2="' + t.f2(p[1] + 21 * d[1]) + '"/>';
        out += '<text class="lab a" style="font-size:15px" font-weight="bold" x="' + t.f2(p[0] + 19 * d[0] - 11 * d[1]) + '" y="' + t.f2(p[1] + 19 * d[1] + 11 * d[0] + 5) + '" text-anchor="middle">' + c + "</text>";
      });
      return out;
    },
  };
})());
