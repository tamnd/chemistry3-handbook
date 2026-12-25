/* P7, chapter 9: the still layer at a turning disc, and the current with a crossing that takes time. See figure.yaml. */
chbFigure("p7-spin-the-disc", (function () {
  var CATION = "#BE123C", ANION = "#1D4ED8", GREY = "#6B7280", INK = "#111827", WATER = "#93C5FD", CURVE = "#0F6868", D = 7e-10, F = 96485.33212;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(0, h)) + '" fill="' + (full ? hex : "none") + '" fill-opacity="0.75" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>'; }
  function limit(n) { return 0.062 * F * Math.pow(D, 2 / 3) * Math.pow(0.89e-6, -1 / 6) * Math.sqrt(2 * Math.PI * n / 60); }   /* mA/cm^2 for 1 mmol/L */
  function X(um) { return 50 + 190 * um / 50; }
  function U(n) { return 300 + 156 * n / 3600; }
  function V(j) { return 200 - 160 * j; }
  return {
    view: "0 0 476 250",
    model: function (v) { var a = limit(v.n), k = Math.pow(10, v.p), j = a * k / (a + k); return { lim: a, j: j, layer: 1e5 * F * D / a, wall: 1 - j / a, k: k, say: j / a > 0.8 ? "way" : j / a < 0.2 ? "crossing" : "both" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', a = [], b = [], k, n, d = X(m.layer);
      out += box(d, 34, 240 - d, 166, WATER, true).replace('0.75', '0.30').replace('stroke-width="1.4"', 'stroke-width="0"') + '<rect x="36" y="34" width="14" height="166" style="' + ink("fill", GREY) + '"/>';
      [0, 10, 20, 30, 40, 50].forEach(function (q) { out += '<line class="axis" x1="' + X(q) + '" y1="200" x2="' + X(q) + '" y2="204"/>' + middle(X(q), 217, t.num(q, 0)); });
      out += path([[d, 34], [d, 200]], INK, 1, 'stroke-dasharray="5 4"') + path([[50, 200 - 140 * m.wall], [d, 60], [240, 60]], CURVE, 2.6) + text(d + (d > 180 ? -5 : 5), 192, t.num(m.layer, 1) + " µm", d > 180 ? 'text-anchor="end"' : "");
      [0, 0.5, 1].forEach(function (q) { out += '<line class="grid" x1="300" y1="' + V(q) + '" x2="456" y2="' + V(q) + '"/>' + text(295, V(q) + 4, t.num(q, 1), 'text-anchor="end"'); });
      [0, 1800, 3600].forEach(function (q) { out += middle(U(q), 217, t.num(q, 0)); });
      for (k = 0; k <= 80; k++) { n = 3600 * k * k / 6400; a.push([U(n), V(limit(n))]); b.push([U(n), V(limit(n) * m.k / (limit(n) + m.k))]); }
      out += '<line class="axis" x1="50" y1="200" x2="240" y2="200"/><line class="axis" x1="300" y1="200" x2="456" y2="200"/><line class="axis" x1="300" y1="200" x2="300" y2="30"/>' + path(a, GREY, 1.6, 'stroke-dasharray="5 4"') + path(b, CURVE, 2.6) + '<circle cx="' + f1(U(v.n)) + '" cy="' + f1(V(m.j)) + '" r="4.5" style="' + ink("fill", INK) + '"/>';
      return out + text(8, 13, vi ? "nồng độ cạnh đĩa" : "concentration at the disc") + text(250, 13, vi ? "dòng điện, mA/cm²" : "current, mA/cm²") + text(240, 232, vi ? "khoảng cách, µm" : "distance, µm", 'text-anchor="end"') + text(456, 232, vi ? "số vòng mỗi phút" : "turns in a minute", 'text-anchor="end"') +
        text(456, 247, vi ? "nét đứt: chỉ có đường đi" : "dashed: the way only", 'text-anchor="end"', GREY);
    }
  };
})());
