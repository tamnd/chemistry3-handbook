/* P8, chapter 11: the electric potential before a charged surface in salt water at 25 °C. See figure.yaml. */
chbFigure("dlv-potential-falls-off", (function () {
  var RED = "#B91C1C", GREY = "#6B7280", VIOLET = "#6D28D9", ONE = 9.61370079831734;                        // ONE is the Debye length in nm at 1 mmol/L
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function X(h) { return 58 + 18.6 * h; }
  function Y(mv) { return 236 - 3.7 * mv; }
  function reach(p) { return ONE / Math.sqrt(Math.pow(10, p)); }
  function curve(v0, len) { var pts = [], k; for (k = 0; k <= 200; k++) pts.push([X(k / 10), Y(v0 * Math.exp(-k / 10 / len))]); return pts; }
  return {
    view: "0 0 460 282",
    model: function (v) {
      var len = reach(v.p), at = v.v0 * Math.exp(-v.h / len);
      return { c: Math.pow(10, v.p), len: len, at: at, say: v.h < 0.5 * len ? "near" : v.h < 3 * len ? "cloud" : "out" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="460" height="282"/>', left = v.h > 13;
      [0, 10, 20, 30, 40, 50].forEach(function (a) { out += '<line class="grid" x1="58" y1="' + f1(Y(a)) + '" x2="430" y2="' + f1(Y(a)) + '"/>' + text(52, Y(a) + 4, a, 'text-anchor="end"'); });
      [0, 5, 10, 15, 20].forEach(function (a) { out += '<line class="axis" x1="' + f1(X(a)) + '" y1="236" x2="' + f1(X(a)) + '" y2="240"/>' + text(X(a), 254, a, 'text-anchor="middle"'); });
      out += '<rect x="58" y="40" width="' + f1(18.6 * Math.min(m.len, 20)) + '" height="196" fill-opacity="0.12" style="' + ink("fill", VIOLET) + '"/>';
      out += '<line class="axis" x1="58" y1="236" x2="430" y2="236"/><line class="axis" x1="58" y1="236" x2="58" y2="40"/>' + path(curve(v.v0, m.len), RED, 2.4);
      out += '<circle cx="' + f1(X(v.h)) + '" cy="' + f1(Y(m.at)) + '" r="5" style="' + ink("fill", RED) + '"/>' + text(X(v.h) + (left ? -8 : 9), Y(m.at) - 9, t.num(m.at, 1) + " mV", left ? 'text-anchor="end"' : "", RED);
      out += text(430, 45, vi ? "dải tím: một độ dài Debye" : "violet band: one Debye length", 'text-anchor="end"', VIOLET);
      return out + text(8, 20, vi ? "điện thế (mV)" : "potential (mV)") + text(430, 274, vi ? "khoảng cách tới bề mặt (nm)" : "distance from the surface (nm)", 'text-anchor="end"');
    }
  };
})());
