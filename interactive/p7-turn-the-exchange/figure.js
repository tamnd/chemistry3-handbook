/* P7, chapter 7: the curve of current against overpotential, with the two numbers of the electrode. See figure.yaml. */
chbFigure("p7-turn-the-exchange", (function () {
  var OXIDIZED = "#B45309", REDUCED = "#86198F", METAL = "#57606B", WATER = "#1F6FB8", ELECTRON = "#0F6868", GREY = "#6B7280", INK = "#111827", B = 96485.33212 / (8.314462618 * 298.15);
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  function current(v, mv) { return Math.pow(10, v.p) * (Math.exp((1 - v.a) * B * mv / 1000) - Math.exp(-v.a * B * mv / 1000)); }
  /* the overpotential in mV that gives the current j, by halving */
  function find(v, j) { var low = -2000, high = 2000, k, mid; for (k = 0; k < 100; k++) { mid = (low + high) / 2; if (current(v, mid) < j) low = mid; else high = mid; } return (low + high) / 2; }
  function X(mv) { return 40 + 396 * (mv + 400) / 800; }
  function Y(j) { return 118 - 20 * j; }
  function curve(v, hex, width, more) {
    var pts = [], a = Math.max(-400, find(v, -5)), b = Math.min(400, find(v, 5)), k, mv;
    for (k = 0; k <= 160; k++) { mv = a + (b - a) * k / 160; pts.push([X(mv), Y(current(v, mv))]); }
    return path(pts, hex, width, more);
  }
  return {
    view: "0 0 476 250",
    model: function (v) { return { j0: Math.pow(10, v.p), right: find(v, 1), left: find(v, -1), say: Math.abs(v.a - 0.5) < 0.001 ? "even" : v.a < 0.5 ? "right" : "left" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>';
      [-4, -2, 2, 4].forEach(function (j) { out += '<line class="grid" x1="40" y1="' + Y(j) + '" x2="436" y2="' + Y(j) + '"/>'; });
      [-4, -2, 0, 2, 4].forEach(function (j) { out += text(35, Y(j) + 4, t.num(j, 0), 'text-anchor="end"'); });
      [-400, -200, 0, 200, 400].forEach(function (mv) { out += '<line class="axis" x1="' + X(mv) + '" y1="218" x2="' + X(mv) + '" y2="222"/>' + middle(X(mv), 234, t.num(mv, 0)); });
      out += '<line class="axis" x1="40" y1="218" x2="436" y2="218"/><line class="axis" x1="40" y1="218" x2="40" y2="18"/>' + path([[40, Y(0)], [436, Y(0)]], INK, 1) + path([[X(0), 18], [X(0), 218]], GREY, 1, 'stroke-dasharray="2 3"');
      out += curve({ p: 0, a: 0.5 }, GREY, 1.4, 'stroke-dasharray="5 4"') + curve(v, REDUCED, 2.8);
      [m.right, m.left].forEach(function (mv, i) { if (Math.abs(mv) <= 400) out += '<line x1="' + f1(X(mv)) + '" y1="' + (Y(1 - 2 * i) - 7) + '" x2="' + f1(X(mv)) + '" y2="' + (Y(1 - 2 * i) + 7) + '" stroke-width="2.4" style="' + ink("stroke", OXIDIZED) + '"/>'; });
      return out + text(8, 12, vi ? "mật độ dòng điện, mA/cm²" : "current density in mA/cm²") + text(436, 248, vi ? "quá thế, mV" : "overpotential in mV", 'text-anchor="end"');
    }
  };
})());
