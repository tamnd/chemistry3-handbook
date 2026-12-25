/* P7, chapter 9: the profile beside a metal in still liquid, and the current at the same time. See figure.yaml. */
chbFigure("p7-drag-the-time", (function () {
  var CATION = "#BE123C", ANION = "#1D4ED8", GREY = "#6B7280", INK = "#111827", CURVE = "#0F6868", D = 7e-10, F = 96485.33212;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(0, h)) + '" fill="' + (full ? hex : "none") + '" fill-opacity="0.75" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>'; }
  /* the error function by its series; good to ten digits for all values used here */
  function erf(x) { var a = x, s = x, k; if (x > 5) return 1; for (k = 1; k < 120; k++) { a = a * 2 * x * x / (2 * k + 1); s += a; } return 2 / Math.sqrt(Math.PI) * Math.exp(-x * x) * s; }
  function layer(s) { return 1e6 * Math.sqrt(Math.PI * D * s); }
  function current(s, c) { return 1e8 * F * D * c / layer(s); }   /* µA/cm^2, c in mmol/L, layer in µm */
  function X(um) { return 36 + 194 * um / 600; }
  function Y(c) { return 206 - 80 * c; }
  function U(s) { return 294 + 166 * s / 100; }
  function V(j) { return 206 - 160 * j / 420; }
  return {
    view: "0 0 476 250",
    model: function (v) { var j = current(v.t, v.c); return { layer: layer(v.t), j: j, q: 2 * j * v.t, say: v.t < 9.75 ? "early" : "late" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', k, a = [], b = [], area = [], first = Math.pow(current(1, v.c) / 420, 2), s, root = Math.sqrt(4 * D * v.t) * 1e6, d = X(m.layer), left = m.layer > 380;
      first = Math.max(first, 0.02);
      [0, 1, 2].forEach(function (q) { out += '<line class="grid" x1="36" y1="' + Y(q) + '" x2="230" y2="' + Y(q) + '"/>' + text(31, Y(q) + 4, t.num(q, 0), 'text-anchor="end"'); });
      [0, 200, 400, 600].forEach(function (q) { out += middle(X(q), 222, t.num(q, 0)); });
      [0, 100, 200, 300, 400].forEach(function (q) { out += '<line class="grid" x1="294" y1="' + f1(V(q)) + '" x2="460" y2="' + f1(V(q)) + '"/>' + text(289, V(q) + 4, t.num(q, 0), 'text-anchor="end"'); });
      [0, 50, 100].forEach(function (q) { out += middle(U(q), 222, t.num(q, 0)); });
      for (k = 0; k <= 150; k++) a.push([X(4 * k), Y(v.c * erf(4 * k / root))]);
      for (k = 0; k <= 150; k++) { s = first * Math.pow(100 / first, k / 150); b.push([U(s), V(current(s, v.c))]); if (s < v.t) area.push([U(s), V(current(s, v.c))]); }
      area = [[294, 206], [294, area.length ? area[0][1] : V(m.j)]].concat(area, [[U(v.t), V(m.j)], [U(v.t), 206]]);
      out += '<polygon points="' + way(area) + '" fill-opacity="0.18" style="' + ink("fill", CURVE) + '"/>' + path([[36, Y(v.c)], [230, Y(v.c)]], GREY, 1.2, 'stroke-dasharray="5 4"') + path(a, CURVE, 2.6) + path([[36, 206], [d, Y(v.c)]], INK, 1.5, 'stroke-dasharray="5 4"') + path([[d, 206], [d, Y(v.c)]], INK, 1) + path(b, CURVE, 2.6) +
        '<circle cx="' + f1(U(v.t)) + '" cy="' + f1(V(m.j)) + '" r="4.5" style="' + ink("fill", INK) + '"/>';
      return out + '<line class="axis" x1="36" y1="206" x2="230" y2="206"/><line class="axis" x1="36" y1="206" x2="36" y2="30"/><line class="axis" x1="294" y1="206" x2="460" y2="206"/><line class="axis" x1="294" y1="206" x2="294" y2="30"/>' +
        text(d + (left ? -5 : 5), 200, t.num(m.layer, 0) + " µm", left ? 'text-anchor="end"' : "") + text(8, 13, vi ? "nồng độ, mmol/L" : "concentration, mmol/L") + text(230, 243, vi ? "khoảng cách, µm" : "distance, µm", 'text-anchor="end"') +
        text(250, 13, vi ? "mật độ dòng điện, µA/cm²" : "current density, µA/cm²") + text(460, 243, vi ? "thời gian, s" : "time, s", 'text-anchor="end"');
    }
  };
})());
