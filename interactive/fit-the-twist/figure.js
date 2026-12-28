/* Q2, chapter 9: three cosines through seven points of the twist of butane by GFN2-xTB; see figure.yaml. */
chbFigure("fit-the-twist", (function () {
  var W = 460, H = 290, X0 = 44, X1 = 446, FOOT = 236, TOP = 40, FIELD = "#C2410C", XTB = "#0F6868";
  var P = [[0, 20.69], [30, 12.05], [60, 2.87], [90, 5.41], [120, 10.74], [150, 5.28], [180, 0.0]];
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function E(a, v) {
    a *= Math.PI / 180;
    return v.one / 2 * (1 + Math.cos(a)) + v.two / 2 * (1 - Math.cos(2 * a)) + v.three / 2 * (1 + Math.cos(3 * a));
  }
  function X(a) { return X0 + (X1 - X0) * a / 180; }
  function Y(e) { return FOOT - (FOOT - TOP) * (Math.max(-6, Math.min(27, e)) + 5) / 30; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = 0;
      P.forEach(function (p) { var d = E(p[0], v) - p[1]; s += d * d; });
      s = Math.sqrt(s / P.length);
      return { rest: s, low: E(60, v), say: s < 0.5 ? "good" : s < 1.5 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", a;
      [-5, 0, 5, 10, 15, 20, 25].forEach(function (y) { out += '<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(y)) + '" y2="' + t.f2(Y(y)) + '"/>' + text("num", X0 - 6, Y(y) + 4, String(y).replace("-", "\u2212"), "end"); });
      for (a = 0; a <= 180; a += 3) d += (a ? "L" : "M") + t.f2(X(a)) + " " + t.f2(Y(E(a, v)));
      P.forEach(function (p) { out += '<line x1="' + t.f2(X(p[0])) + '" x2="' + t.f2(X(p[0])) + '" y1="' + t.f2(Y(p[1])) + '" y2="' + t.f2(Y(E(p[0], v))) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1;stroke-dasharray:2 2"/>'; });
      out += '<path d="' + d + '" style="fill:none;stroke:' + ink(FIELD) + ';stroke-width:2.6"/>';
      P.forEach(function (p) { out += '<circle cx="' + t.f2(X(p[0])) + '" cy="' + t.f2(Y(p[1])) + '" r="4.5" style="fill:var(--paper, #ffffff);stroke:' + ink(XTB) + ';stroke-width:2"/>'; });
      out += '<path class="axis" d="M' + X0 + " " + TOP + "V" + FOOT + "H" + X1 + '" style="fill:none"/>';
      [0, 30, 60, 90, 120, 150, 180].forEach(function (x) { out += '<line class="axis" x1="' + t.f2(X(x)) + '" x2="' + t.f2(X(x)) + '" y1="' + FOOT + '" y2="' + (FOOT + 4) + '"/>' + text("num", X(x) - (x > 170 ? 6 : 0), FOOT + 17, x); });
      out += text("lab", 8, 20, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start") + text("lab", (X0 + X1) / 2, FOOT + 40, vi ? "góc xoắn, độ" : "angle of twist, degrees");
      return out + text("lab", X1, 20, vi ? "vòng: GFN2-xTB" : "rings: GFN2-xTB", "end", XTB);
    }
  };
})());
