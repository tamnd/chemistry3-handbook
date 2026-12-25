/* P7, chapter 8: a gel with fixed charges in salt water. See figure.yaml. */
chbFigure("p7-donnan-dial", (function () {
  var CATION = "#BE123C", ANION = "#1D4ED8", GREY = "#6B7280", INK = "#111827", CURVE = "#0F6868", RT = 1000 * 8.314462618 * 298.15 / 96485.33212;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(0, h)) + '" fill="' + (full ? hex : "none") + '" fill-opacity="0.75" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>'; }
  function volts(x, p) { return RT * Math.asinh(x / (2 * Math.pow(10, p))); }
  function X(p) { return 44 + 216 * (p + 4) / 5; }
  function Y(mv) { return 116 - 0.45 * mv; }
  function curve(x, hex, width, more) { var pts = [], k; for (k = 0; k <= 100; k++) pts.push([X(-4 + k / 20), Y(volts(x, -4 + k / 20))]); return path(pts, hex, width, more); }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var c = Math.pow(10, v.p), u = Math.asinh(v.x / (2 * c));
      return { salt: c, mv: RT * u, plus: c * Math.exp(-u), minus: c * Math.exp(u), say: Math.abs(v.x) < 0.001 ? "none" : v.x < 0 ? "minus" : "plus" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', scale, a, b, f = Math.abs(m.say === "none" ? 0 : v.x);
      [-200, -100, 0, 100, 200].forEach(function (mv) { out += '<line class="grid" x1="44" y1="' + Y(mv) + '" x2="260" y2="' + Y(mv) + '"/>' + text(39, Y(mv) + 4, t.num(mv, 0), 'text-anchor="end"'); });
      [[-4, 4], [-2, 2], [0, 0]].forEach(function (q) { out += '<line class="axis" x1="' + f1(X(q[0])) + '" y1="210" x2="' + f1(X(q[0])) + '" y2="214"/>' + middle(X(q[0]), 226, t.num(Math.pow(10, q[0]), q[1])); });
      out += '<line class="axis" x1="44" y1="210" x2="260" y2="210"/><line class="axis" x1="44" y1="210" x2="44" y2="22"/>' + path([[44, Y(0)], [260, Y(0)]], INK, 1) + curve(-0.1, GREY, 1.4, 'stroke-dasharray="5 4"') + curve(v.x, CURVE, 2.6) +
        '<circle cx="' + f1(X(v.p)) + '" cy="' + f1(Y(m.mv)) + '" r="4.5" style="' + ink("fill", INK) + '"/>' + text(8, 13, vi ? "điện áp của gel, mV" : "voltage of the gel, mV") + text(260, 244, vi ? "muối bên ngoài, mol/L" : "salt outside, mol/L", 'text-anchor="end"');
      /* the charges in the gel: two columns, always of the same height, whole = moves, empty = fixed */
      scale = 150 / Math.max(m.plus, m.minus); a = m.plus * scale; b = m.minus * scale; f = f * scale;
      out += middle(384, 13, vi ? "điện tích trong gel" : "charges in the gel") + box(320, 186 - a, 50, a, CATION, true) + box(398, 186 - b, 50, b, ANION, true);
      if (m.say === "minus") out += box(398, 186 - b - f, 50, f, ANION, false);
      if (m.say === "plus") out += box(320, 186 - a - f, 50, f, CATION, false);
      return out + middle(345, 202, vi ? "dương" : "plus", CATION) + middle(423, 202, vi ? "âm" : "minus", ANION) + box(300, 218, 12, 10, GREY, true) + text(317, 227, vi ? "di chuyển" : "moves") + box(392, 218, 12, 10, GREY, false) + text(409, 227, vi ? "cố định" : "fixed");
    }
  };
})());
