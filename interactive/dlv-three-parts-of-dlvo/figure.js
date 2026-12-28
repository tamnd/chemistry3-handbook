/* P8, chapter 11: push, pull and sum for two equal balls with r = 100 nm and a Hamaker constant of 1e-20 J. See figure.yaml. */
chbFigure("dlv-three-parts-of-dlvo", (function () {
  var RED = "#B91C1C", BLUE = "#1D4ED8", ORANGE = "#C2410C", INK = "#111827", ONE = 9.61370079831734, U = 102.7703164843434, FRONT = 0.1059562463907902, PULL = 20.24420178892034;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function push(h, v) { var s = U * Math.tanh(v.phi / U); return FRONT * s * s * Math.exp(-h * Math.sqrt(v.c) / ONE); }
  function pull(h) { return -PULL / h; }
  function sum(h, v) { return push(h, v) + pull(h); }
  function X(h) { return 58 + 24.8 * h; }
  function Y(e) { return 178 - 1.1 * e; }
  function curve(f) { var pts = [], k, e; for (k = 0; k <= 740; k++) { e = f(0.2 + k / 50); if (e >= -50 && e <= 125) pts.push([X(0.2 + k / 50), Y(e)]); } return pts; }
  return {
    view: "0 0 460 282",
    model: function (v) {
      var h = 0.3;
      while (h < 15 && sum(h + 0.005, v) >= sum(h, v)) h += 0.005;
      var top = sum(h, v);
      return { len: ONE / Math.sqrt(v.c), top: top, gap: h, say: top <= 0 ? "none" : top < 5 ? "low" : top < 15 ? "middle" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="460" height="282"/>';
      [-50, 0, 50, 100].forEach(function (a) { out += '<line class="' + (a === 0 ? "axis" : "grid") + '" x1="58" y1="' + f1(Y(a)) + '" x2="430" y2="' + f1(Y(a)) + '"/>' + text(52, Y(a) + 4, String(a).replace("-", "\u2212"), 'text-anchor="end"'); });
      [0, 5, 10, 15].forEach(function (a) { out += '<line class="axis" x1="' + f1(X(a)) + '" y1="233" x2="' + f1(X(a)) + '" y2="237"/>' + text(X(a), 251, a, 'text-anchor="middle"'); });
      out += '<line class="axis" x1="58" y1="233" x2="430" y2="233"/><line class="axis" x1="58" y1="233" x2="58" y2="40"/>';
      out += path(curve(function (h) { return push(h, v); }), ORANGE, 1.6, 'stroke-dasharray="7 4"') + path(curve(pull), BLUE, 1.6, 'stroke-dasharray="2 4"') + path(curve(function (h) { return sum(h, v); }), INK, 2.6);
      out += '<circle cx="' + f1(X(m.gap)) + '" cy="' + f1(Y(m.top)) + '" r="5" style="' + ink("fill", RED) + '"/>';
      out += text(430, 46, vi ? "nét đứt: phần đẩy" : "dashed: push of the clouds", 'text-anchor="end"', ORANGE) + text(430, 62, vi ? "nét chấm: phần hút" : "dotted: pull of the bodies", 'text-anchor="end"', BLUE) + text(430, 82, vi ? "nét liền: tổng" : "solid: sum", 'text-anchor="end"', INK) + text(430, 98, (vi ? "đỉnh đồi: " : "top of the hill: ") + t.num(m.top, 1) + " kT", 'text-anchor="end"', RED);
      return out + text(8, 20, vi ? "năng lượng (kT)" : "energy (kT)") + text(430, 274, vi ? "khe giữa hai bề mặt (nm)" : "gap between the surfaces (nm)", 'text-anchor="end"');
    }
  };
})());
