/* P8, chapter 10: a walk without an aim in equal steps, and a tenth of it under a lens. See figure.yaml. */
chbFigure("stl-path-of-a-grain", (function () {
  var GREY = "#6B7280", RED = "#B91C1C", INK = "#111827";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function walk(n, which) {
    var s = 7919 * which + 13, x = 0, y = 0, pts = [[0, 0]], k, a;
    for (k = 0; k < n; k++) {
      s = (s * 16807) % 2147483647;
      a = 2 * Math.PI * s / 2147483647;
      x += Math.cos(a);
      y += Math.sin(a);
      pts.push([x, y]);
    }
    return pts;
  }
  function frame(pts) {
    var a = pts.map(function (p) { return p[0]; }), b = pts.map(function (p) { return p[1]; });
    return [Math.min.apply(null, a), Math.max.apply(null, a), Math.min.apply(null, b), Math.max.apply(null, b)];
  }
  function fit(pts, f, x0, y0, side) {
    var k = side / Math.max(f[1] - f[0], f[3] - f[2]), cx = (f[0] + f[1]) / 2, cy = (f[2] + f[3]) / 2, each = Math.ceil(pts.length / 700);
    return { k: k, x: function (x) { return x0 + side / 2 + k * (x - cx); }, y: function (y) { return y0 + side / 2 - k * (y - cy); }, thin: pts.filter(function (p, i) { return i % each === 0 || i === pts.length - 1; }) };
  }
  return {
    view: "0 0 460 262",
    model: function (v) {
      var n = Math.round(v.n), pts = walk(n, v.which), e = pts[n], got = Math.sqrt(e[0] * e[0] + e[1] * e[1]), typical = Math.sqrt(n);
      return { typical: typical, got: got, say: got < 0.5 * typical ? "near" : got > 1.5 * typical ? "far" : "usual" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.n), all = walk(n, v.which), i = Math.round(0.45 * n), part = all.slice(i, i + Math.round(n / 10) + 1);
      var A = fit(all, frame(all), 16, 34, 196), g = frame(part), B = fit(part, g, 252, 38, 188);
      var bx = A.x(g[0]) - 3, by = A.y(g[3]) - 3, bw = A.k * (g[1] - g[0]) + 6, bh = A.k * (g[3] - g[2]) + 6;
      function on(F) { return function (p) { return [F.x(p[0]), F.y(p[1])]; }; }
      function end(p, hex, r) { return '<circle cx="' + f1(A.x(p[0])) + '" cy="' + f1(A.y(p[1])) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }
      return '<rect class="bg" x="0" y="0" width="460" height="262"/>' + path(A.thin.map(on(A)), GREY, 0.9) + path(fit(part, g, 0, 0, 1).thin.map(on(A)), RED, 1.1) +
        '<rect x="' + f1(bx) + '" y="' + f1(by) + '" width="' + f1(bw) + '" height="' + f1(bh) + '" fill="none" stroke-width="1.4" style="' + ink("stroke", RED) + '"/>' +
        '<rect x="246" y="32" width="200" height="200" fill="none" stroke-width="1.4" style="' + ink("stroke", RED) + '"/>' + path(B.thin.map(on(B)), RED, 1.1) + end(all[0], INK, 3) + end(all[n], INK, 5) +
        text(16, 20, vi ? "cả đường đi" : "the whole walk") + text(246, 20, vi ? "một phần mười, phóng to" : "a tenth of it, larger", "", RED) + text(16, 252, vi ? "chấm nhỏ: bắt đầu, chấm lớn: kết thúc" : "small dot: start, large dot: end") + text(446, 252, vi ? "mô phỏng" : "simulated", 'text-anchor="end"');
    }
  };
})());
