/* I2, chapter 7: one cube of a spinel, built in three steps and turned; see figure.yaml. Places in parts of the edge, magnesium on the corners. */
chbFigure("spinel-cell", (function () {
  var S = chbSpace, W = 440, H = 290, U = 0.238715, EDGE = 832.88, LINE = "#1a1a1a", ATOMS = [], EDGES = [], BONDS = [];
  var KINDS = [{ en: "magnesium", vi: "magnesium", fill: "#94A3B8", r: 9, n: 8, near: { en: "4 oxygen near", vi: "4 oxygen ở gần" } },
    { en: "chromium", vi: "chromium", fill: "#0F6868", r: 8, n: 16, near: { en: "6 oxygen near", vi: "6 oxygen ở gần" } },
    { en: "oxygen", vi: "oxygen", fill: "#DC2626", r: 4.5, n: 32, near: { en: "1 Mg, 3 Cr near", vi: "1 Mg, 3 Cr ở gần" } }];
  function put(kind, q) {
    [[0, 0, 0], [0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]].forEach(function (f) {
      ATOMS.push({ kind: kind, p: q.map(function (a, i) { var x = (((a + f[i] - 0.375) % 1) + 1) % 1; return x > 1 - 1e-9 || x < 1e-9 ? 0 : x; }) });
    });
  }
  [[0.375, 0.375, 0.375], [0.125, 0.625, 0.125]].forEach(function (q) { put(0, q); });
  [[0, 0, 0], [0.75, 0.25, 0.5], [0.25, 0.5, 0.75], [0.5, 0.75, 0.25]].forEach(function (q) { put(1, q); });
  [[U, U, U], [0.75 - U, 0.25 - U, U + 0.5], [0.25 - U, U + 0.5, 0.75 - U], [U + 0.5, 0.75 - U, 0.25 - U]].forEach(function (q) {
    put(2, q);
    put(2, q.map(function (a) { return -a; }));
  });
  ATOMS.slice().forEach(function (a) {                                                 // the same magnesium ions on the other corners and faces
    if (a.kind) return;
    for (var m = 1; m < 8; m++) {
      var q = [a.p[0] + (m & 1), a.p[1] + ((m >> 1) & 1), a.p[2] + (m >> 2)];
      if (Math.max(q[0], q[1], q[2]) < 1 + 1e-9) ATOMS.push({ kind: 0, p: q });
    }
  });
  function far(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  ATOMS.forEach(function (a) {
    if (a.kind < 2) ATOMS.forEach(function (b) { if (b.kind === 2 && EDGE * far(a.p, b.p) < 205) BONDS.push([a, b]); });
  });
  for (var i = 0; i < 8; i++) for (var j = 0; j < 3; j++) if (!((i >> j) & 1)) EDGES.push([i, i | (1 << j)].map(function (n) { return [n & 1, (n >> 1) & 1, n >> 2]; }));

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { metal: v.show > 1 ? 24 : 8, oxygen: v.show > 2 ? 32 : 0, say: ["first", "second", "third"][v.show - 1] }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 148, cy: H / 2, scale: 132 }, all = [], lang = t.lang === "vi" ? "vi" : "en";
      function at(p) { return S.place([p[0] - 0.5, p[1] - 0.5, p[2] - 0.5], o, true); }
      function stick(a, b, colour, wide) {
        var p = at(a), q = at(b);
        all.push({ z: (p.z + q.z) / 2 - 0.02, svg: '<line style="stroke:' + colour + '" stroke-width="' + wide + '" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
      }
      EDGES.forEach(function (e) { stick(e[0], e[1], "var(--ink, #1a1a1a)", 1); });
      if (v.show > 2) BONDS.forEach(function (e) { stick(e[0].p, e[1].p, KINDS[e[0].kind].fill, e[0].kind ? 1.4 : 3); });
      ATOMS.forEach(function (a) {
        if (a.kind >= v.show) return;
        var q = at(a.p), k = KINDS[a.kind];
        all.push({ z: q.z + 0.04, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(k.r * q.f) + '" fill="' + k.fill + '" stroke="' + LINE + '" stroke-width="0.8"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      KINDS.slice(0, v.show).forEach(function (k, i) {
        var y = 66 + 56 * i;
        out += '<circle cx="306" cy="' + (y - 5) + '" r="' + k.r + '" fill="' + k.fill + '" stroke="' + LINE + '" stroke-width="0.8"/>';
        out += '<text class="lab" x="322" y="' + y + '">' + k[lang] + ": " + k.n + "</text>";
        if (v.show > 2) out += '<text class="num" x="322" y="' + (y + 18) + '">' + k.near[lang] + "</text>";
      });
      return out + '<text class="num" x="298" y="' + (H - 18) + '">' + (lang === "vi" ? "cạnh 832,9 pm" : "edge 832.9 pm") + "</text>";
    },
  };
})());
