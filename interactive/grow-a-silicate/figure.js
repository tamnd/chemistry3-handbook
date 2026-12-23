/* I1, chapter 8: tetrahedra that share corners, from above. Lengths in units of one edge. See figure.yaml. */
chbFigure("grow-a-silicate", (function () {
  var W = 440, H = 270, FACE = "#F4E3B2", FREE = "#C30503", BOTH = "#0F6868", R = 1 / Math.sqrt(3), P = Math.PI;
  function row(n, y, up) {
    var out = [], i, u;
    for (i = 0; i < n; i++) { u = (i % 2 === 0) === up; out.push([i + 0.5, y + (u ? R / 2 : -R / 2), u ? 90 : -90]); }
    return out;
  }
  function ring(n) {
    var out = [], d = R / 2 + 0.5 / Math.tan(P / n), i, a;
    for (i = 0; i < n; i++) { a = 90 + 360 * i / n; out.push([d * Math.cos(a * P / 180), d * Math.sin(a * P / 180), a]); }
    return out;
  }
  var SHARED = [0, 1, 2, 2, 2.5, 3, 4], NAMES = ["island", "pair", "ring", "chain", "double", "sheet", "frame"];
  var SIZE = [150, 110, 72, 58, 58, 42, 62], T = Math.sqrt(3);
  var LIST = [[[0, 0, 90]], [[-R, 0, 0], [R, 0, 180]], ring(6), row(6, 0, true), row(6, 0, true).concat(row(6, T, false)),
    row(7, 0, true).concat(row(7, T, false), row(7, 2 * T, true)), []];
  [-1, 0, 1].forEach(function (i) { [-1, 0, 1].forEach(function (j) { LIST[6].push([i, j, (i + j) % 2 ? 14 : -14]); }); });
  function corners(p, frame) {
    return (frame ? [0, 90, 180, 270] : [0, 120, 240]).map(function (a) {
      var r = frame ? 0.5 / Math.cos(14 * P / 180) : R;
      return [p[0] + r * Math.cos((p[2] + a) * P / 180), p[1] + r * Math.sin((p[2] + a) * P / 180)];
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = SHARED[v.pattern];
      return { s: s, ratio: 4 - s / 2, charge: s - 4, say: NAMES[v.pattern] };
    },
    draw: function (v, m, t) {
      var frame = v.pattern === 6, k = SIZE[v.pattern], solids = LIST[v.pattern].map(function (p) { return corners(p, frame); });
      var all = [].concat.apply([], solids), xs = all.map(function (p) { return p[0]; }), ys = all.map(function (p) { return p[1]; });
      var mx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2, my = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
      function X(p) { return t.f2(W / 2 + k * (p[0] - mx)); }
      function Y(p) { return t.f2(H / 2 - k * (p[1] - my)); }
      function dot(p, r, c) { return '<circle cx="' + X(p) + '" cy="' + Y(p) + '" r="' + r + '" fill="' + c + '" stroke="#1a1a1a" stroke-width="0.8"/>'; }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      solids.forEach(function (q) {
        out.push('<polygon points="' + q.map(function (p) { return X(p) + "," + Y(p); }).join(" ") + '" fill="' + FACE + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;stroke-linejoin:round"/>');
        if (frame) [[0, 2], [1, 3]].forEach(function (d) { out.push('<line x1="' + X(q[d[0]]) + '" y1="' + Y(q[d[0]]) + '" x2="' + X(q[d[1]]) + '" y2="' + Y(q[d[1]]) + '" stroke="#6B7280" stroke-width="0.9"/>'); });
      });
      all.forEach(function (p, i) {
        // at the end of a piece the pattern goes on: such a corner is shared too
        var line = Math.abs(p[1] / T - Math.round(p[1] / T)) < 1e-6, more = v.pattern > 4 || (v.pattern > 2 && line);
        var two = more || all.some(function (q, j) { return j !== i && Math.hypot(p[0] - q[0], p[1] - q[1]) < 1e-6; });
        out.push(dot(p, two ? 7 : 5.5, two ? BOTH : FREE));
      });
      if (!frame) LIST[v.pattern].forEach(function (p) { out.push(dot(p, 6.5, FREE)); });
      out.push('<circle cx="16" cy="18" r="7" fill="' + BOTH + '" stroke="#1a1a1a" stroke-width="0.8"/><text class="lab" x="29" y="22">' + (t.lang === "vi" ? "chung" : "shared") + "</text>");
      out.push('<circle cx="16" cy="40" r="6" fill="' + FREE + '" stroke="#1a1a1a" stroke-width="0.8"/><text class="lab" x="29" y="44">' + (t.lang === "vi" ? "tự do" : "free") + "</text>");
      return out.join("");
    }
  };
})());
