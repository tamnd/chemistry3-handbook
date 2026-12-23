/* S15, chapter 2: one cube of the silicon crystal to turn, and the share of each atom; see figure.yaml. Places in parts of the edge. */
chbFigure("turn-the-silicon-cell", (function () {
  var S = chbSpace, W = 440, H = 270, LINE = "#1a1a1a", ATOMS = [], EDGES = [], BONDS = [];
  var KINDS = [{ en: "corners", vi: "ở góc", fill: "#1D4ED8", part: "⅛", n: 8, sum: 1 }, { en: "faces", vi: "ở mặt", fill: "#B45309", part: "½", n: 6, sum: 3 },
    { en: "inside", vi: "bên trong", fill: "#0F6868", part: "1", n: 4, sum: 4 }];
  var i, j, k;
  for (i = 0; i < 2; i++) for (j = 0; j < 2; j++) for (k = 0; k < 2; k++) ATOMS.push({ p: [i, j, k], kind: 0 });
  [[0.5, 0.5, 0], [0.5, 0.5, 1], [0.5, 0, 0.5], [0.5, 1, 0.5], [0, 0.5, 0.5], [1, 0.5, 0.5]].forEach(function (p) { ATOMS.push({ p: p, kind: 1 }); });
  [[0.25, 0.25, 0.25], [0.75, 0.75, 0.25], [0.75, 0.25, 0.75], [0.25, 0.75, 0.75]].forEach(function (p) { ATOMS.push({ p: p, kind: 2 }); });
  function far(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  ATOMS.forEach(function (a, i) {
    ATOMS.slice(i + 1).forEach(function (b) {
      var d = far(a.p, b.p);
      if (Math.abs(d - Math.sqrt(3) / 4) < 1e-6) BONDS.push([a.p, b.p]);
      if (a.kind === 0 && b.kind === 0 && Math.abs(d - 1) < 1e-6) EDGES.push([a.p, b.p]);
    });
  });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var drawn = 0, own = 0;
      KINDS.slice(0, v.step).forEach(function (q) { drawn += q.n; own += q.sum; });
      return { drawn: drawn, own: own, say: ["guess", "corners", "faces", "inside"][v.step] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 150, cy: H / 2, scale: 128 }, all = [], vi = t.lang === "vi";
      function at(p) { return S.place([p[0] - 0.5, p[1] - 0.5, p[2] - 0.5], o, true); }
      function part(a, b, s) { return [a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s]; }
      function stick(a, b, colour, wide) {
        for (var s = 0; s < 4; s++) {
          var p = at(part(a, b, s / 4)), q = at(part(a, b, (s + 1) / 4));
          all.push({ z: (p.z + q.z) / 2 - 0.02, svg: '<line style="stroke:' + colour + '" stroke-width="' + wide + '" stroke-linecap="round" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
        }
      }
      EDGES.forEach(function (e) { stick(e[0], e[1], "var(--ink, #1a1a1a)", 1); });
      BONDS.forEach(function (e) { stick(e[0], e[1], "#8A93A0", 3); });
      ATOMS.forEach(function (a) {
        var q = at(a.p), on = a.kind < v.step;
        all.push({ z: q.z + 0.12, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(9 * q.f) + '" fill="' + (on ? KINDS[a.kind].fill : "#D5D9E0") + '" stroke="' + LINE + '" stroke-width="1"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      KINDS.forEach(function (q, i) {
        var y = 70 + 34 * i;
        if (i >= v.step) return;
        out += '<circle cx="292" cy="' + (y - 5) + '" r="7" fill="' + q.fill + '" stroke="' + LINE + '" stroke-width="0.8"/>';
        out += '<text class="lab" x="306" y="' + y + '">' + q.n + " " + q[vi ? "vi" : "en"] + " × " + q.part + " = " + q.sum + "</text>";
      });
      if (v.step) out += '<line class="line" x1="286" y1="' + (50 + 34 * v.step) + '" x2="424" y2="' + (50 + 34 * v.step) + '"/><text class="lab" x="306" y="' + (74 + 34 * v.step) + '">' + (vi ? "thuộc về khối: " : "of this cube: ") + m.own + "</text>";
      return out + '<text class="num" x="292" y="' + (H - 14) + '">' + (vi ? "cạnh 0,543 nm" : "edge 0.543 nm") + "</text>";
    },
  };
})());
