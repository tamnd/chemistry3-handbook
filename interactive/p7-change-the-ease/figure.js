/* P7, chapter 8: the voltage of a cell between the balance of potassium and that of sodium. See figure.yaml. */
chbFigure("p7-change-the-ease", (function () {
  var CATION = "#BE123C", ANION = "#1D4ED8", GREY = "#6B7280", INK = "#111827", CURVE = "#0F6868", RT = 1000 * 8.314462618 * 310.15 / 96485.33212;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(0, h)) + '" fill="' + (full ? hex : "none") + '" fill-opacity="0.75" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>'; }
  function volts(p, o) { var r = Math.pow(10, p); return RT * Math.log((o + 145 * r) / (100 + 12 * r)); }
  function X(p) { return 44 + 396 * (p + 4) / 8; }
  function Y(mv) { return 90 - 0.85 * mv; }
  function curve(o, hex, width, more) { var pts = [], k; for (k = 0; k <= 160; k++) pts.push([X(-4 + k / 20), Y(volts(-4 + k / 20, o))]); return path(pts, hex, width, more); }
  return {
    view: "0 0 476 250",
    model: function (v) { var mv = volts(v.p, v.o), ek = RT * Math.log(v.o / 100), ena = RT * Math.log(145 / 12); return { ratio: Math.pow(10, v.p), mv: mv, ek: ek, say: mv < (ek + ena) / 2 ? "potassium" : "sodium" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', na = Y(RT * Math.log(145 / 12)), k = Y(m.ek);
      out += '<rect x="44" y="' + f1(na) + '" width="396" height="' + f1(k - na) + '" fill="' + CATION + '" fill-opacity="0.08"/>';
      [-100, -50, 0, 50].forEach(function (mv) { out += '<line class="grid" x1="44" y1="' + Y(mv) + '" x2="440" y2="' + Y(mv) + '"/>' + text(39, Y(mv) + 4, t.num(mv, 0), 'text-anchor="end"'); });
      [[-4, 4], [-2, 2], [0, 0], [2, 0], [4, 0]].forEach(function (q) { out += '<line class="axis" x1="' + X(q[0]) + '" y1="208" x2="' + X(q[0]) + '" y2="212"/>' + middle(X(q[0]), 224, t.num(Math.pow(10, q[0]), q[1])); });
      out += '<line class="axis" x1="44" y1="208" x2="440" y2="208"/><line class="axis" x1="44" y1="208" x2="44" y2="20"/>' +
        path([[44, na], [440, na]], CATION, 1.3, 'stroke-dasharray="5 4"') + path([[44, k], [440, k]], CATION, 1.3, 'stroke-dasharray="5 4"') + curve(4, GREY, 1.3, 'stroke-dasharray="2 3"') + curve(v.o, CURVE, 2.6) +
        '<circle cx="' + f1(X(v.p)) + '" cy="' + f1(Y(m.mv)) + '" r="4.5" style="' + ink("fill", INK) + '"/>' +
        text(50, na + 15, vi ? "sodium cân bằng" : "sodium at rest", "", CATION) + text(436, k - 6, vi ? "potassium cân bằng" : "potassium at rest", 'text-anchor="end"', CATION);
      return out + text(8, 13, vi ? "điện áp, trong trừ ngoài, mV" : "inside minus outside, mV") + text(440, 243, vi ? "độ thấm của sodium chia cho độ thấm của potassium" : "ease of sodium divided by ease of potassium", 'text-anchor="end"');
    }
  };
})());
